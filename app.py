from neural_network_class import NeuralNetworkClass as NeuralNetwork
from tensorflow.keras.datasets import mnist
from PIL import Image
import numpy as np
import random, json, time, traceback, threading
from queue import Queue, Empty
from flask import Flask, render_template, request, jsonify, Response, stream_with_context

app = Flask(__name__)

# ── Dataset ──────────────────────────────────────────────
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# ── Network ───────────────────────────────────────────────
nn = NeuralNetwork()

# Global lock — all nn access must hold this
nn_lock = threading.Lock()

# ── Current image state (shared for live display) ─────────
current_image_state = {
    "pixels":    [],     # flat list of 784 floats [0,1]
    "label":     None,   # int ground-truth label (None during user predict)
    "predicted": None,   # int predicted label
    "mode":      "idle", # "train" | "test" | "predict" | "idle"
}
img_lock = threading.Lock()

# ── Training stop flag ─────────────────────────────────────
# Set to True to request all training threads to stop.
_stop_training = threading.Event()

# ── Background accuracy state ──────────────────────────────
_bg_accuracy = {"value": None, "running": False}
_bg_acc_lock = threading.Lock()

nn.defLayer()
for _ in range(28*28): nn.defNeuron(0)

nn.defLayer()
for _ in range(64): nn.defNeuron(1)

nn.defLayer()
for _ in range(64): nn.defNeuron(2)

nn.defLayer()
for _ in range(10): nn.defNeuron(3)

nn.initialize()

# ── Helpers ───────────────────────────────────────────────
def preprocess(image):
    return image.flatten() / 255.0

# Fixed evaluation set for stable cost reporting (not used for training)
_eval_indices = random.sample(range(len(x_train)), 100)

def eval_cost():
    """Compute average cost over a fixed 100-sample eval set. Holds nn_lock."""
    total = 0.0
    with nn_lock:
        for idx in _eval_indices:
            image = preprocess(x_train[idx])
            label = int(y_train[idx])
            for i, val in enumerate(image): nn.setInput(i, val)
            nn.forwardPropagation()
            for i in range(10): nn.setExpected(i, 1.0 if i == label else 0.0)
            total += nn.costFunction()
    return total / len(_eval_indices)

def run_bg_accuracy(samples=100):
    """Run /test in a background thread and store result in _bg_accuracy."""
    with _bg_acc_lock:
        if _bg_accuracy["running"]:
            return   # already running, skip
        _bg_accuracy["running"] = True

    def _worker():
        try:
            indices = random.sample(range(len(x_test)), min(samples, len(x_test)))
            correct = 0
            for idx in indices:
                image = preprocess(x_test[idx])
                label = int(y_test[idx])
                with nn_lock:
                    for j, val in enumerate(image): nn.setInput(j, val)
                    nn.forwardPropagation()
                    output = list(nn.neurons[-1])
                pred = output.index(max(output))
                if pred == label:
                    correct += 1
            acc = correct / len(indices)
            with _bg_acc_lock:
                _bg_accuracy["value"] = round(acc, 4)
        finally:
            with _bg_acc_lock:
                _bg_accuracy["running"] = False

    t = threading.Thread(target=_worker, daemon=True)
    t.start()

def train_step(batch_size=10, learning_rate=0.01):
    """Train one batch. Holds nn_lock for each sample individually."""
    indices = random.sample(range(len(x_train)), batch_size)
    for idx in indices:
        if _stop_training.is_set():
            return
        image = preprocess(x_train[idx])
        label = int(y_train[idx])
        with nn_lock:
            for i, val in enumerate(image): nn.setInput(i, val)
            for i in range(10): nn.setExpected(i, 1.0 if i == label else 0.0)
            nn.backPropagation(learning_rate)
            output = list(nn.neurons[-1])
        pred = output.index(max(output)) if output else 0
        with img_lock:
            current_image_state["pixels"]    = [float(v) for v in image]
            current_image_state["label"]     = label
            current_image_state["predicted"] = pred
            current_image_state["mode"]      = "train"

def predict_image(file_path):
    img = Image.open(file_path).convert("L").resize((28, 28))
    flat = (np.array(img) / 255.0).flatten()
    with nn_lock:
        for i, val in enumerate(flat): nn.setInput(i, val)
        nn.forwardPropagation()
        output = list(nn.neurons[-1])
    return output.index(max(output)), output

def sse(event, data):
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"

# ── Routes ────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/weights", methods=["GET"])
def get_weights():
    layer = request.args.get("layer", type=int)
    with nn_lock:
        if layer is not None:
            if 0 <= layer < len(nn.weights) and nn.weights[layer]:
                return jsonify({
                    "ok": True,
                    "layer": layer,
                    "weights": [[float(w) for w in row] for row in nn.weights[layer]],
                    "biases": [float(b) for b in nn.biases[layer]] if nn.biases[layer] else [],
                })
            else:
                return jsonify({"ok": False, "msg": f"Invalid layer: {layer}"})
        else:
            return jsonify({
                "ok": True,
                "weights": [[[float(w) for w in row] for row in lyr] for lyr in nn.weights if lyr],
                "biases":  [[float(b) for b in lyr] for lyr in nn.biases if lyr],
            })


@app.route("/predict_canvas", methods=["POST"])
def predict_canvas():
    """Predict from canvas drawing. Runs independently of training (uses nn_lock)."""
    import base64
    from io import BytesIO
    try:
        image_data = request.json.get("image", "")
        if "," in image_data:
            image_data = image_data.split(",", 1)[1]
        img_bytes = base64.b64decode(image_data)
        img = Image.open(BytesIO(img_bytes)).convert("L").resize((28, 28))
        flat = (np.array(img) / 255.0).flatten()

        with nn_lock:
            for i, val in enumerate(flat): nn.setInput(i, float(val))
            nn.forwardPropagation()
            output = list(nn.neurons[-1])

        pred   = output.index(max(output))
        conf   = max(output)
        scores = {str(i): round(output[i], 4) for i in range(10)}

        with img_lock:
            current_image_state["pixels"]    = [float(v) for v in flat]
            current_image_state["label"]     = None
            current_image_state["predicted"] = pred
            current_image_state["mode"]      = "predict"

        return jsonify({"ok": True, "digit": pred, "confidence": round(conf, 4), "scores": scores})
    except Exception as e:
        return jsonify({"ok": False, "msg": f"Prediction error: {e}", "trace": traceback.format_exc()})


@app.route("/stop_training", methods=["POST"])
def stop_training():
    """Signal all training threads to stop cleanly."""
    _stop_training.set()
    return jsonify({"ok": True, "msg": "Stop signal sent"})


@app.route("/command", methods=["POST"])
def command():
    cmd = request.json.get("command", "").strip()

    def generate():
        try:
            parts = cmd.split()
            if not parts:
                yield sse("error", {"msg": "Empty command"}); yield sse("done", {}); return

            action = parts[0]

            # /train ─────────────────────────────────────────
            if action == "/train":
                minutes   = float(parts[1]) if len(parts) > 1 else 1.0
                lr        = float(parts[2]) if len(parts) > 2 else 0.01
                instances = int(parts[3])   if len(parts) > 3 else 1
                duration  = minutes * 60.0

                # Clear any previous stop signal
                _stop_training.clear()

                if instances == 1:
                    yield sse("log", {"type": "init", "msg": f"Training for {minutes} min, lr={lr}, batch=10"})
                    t0           = time.time()
                    last_report  = t0
                    report_every = max(5.0, duration / 20)
                    step = 0
                    while True:
                        if _stop_training.is_set():
                            yield sse("log", {"type": "info", "msg": "Training stopped by user."})
                            break
                        elapsed = time.time() - t0
                        if elapsed >= duration:
                            break
                        train_step(learning_rate=lr)
                        step += 1
                        if (time.time() - last_report) >= report_every:
                            elapsed      = time.time() - t0
                            cost         = eval_cost()
                            pct          = min(99, int(elapsed / duration * 100))
                            remaining    = max(0, duration - elapsed)
                            yield sse("log", {"type": "fwd", "msg": f"Step {step} | {elapsed:.0f}s/{duration:.0f}s ({pct}%) | cost={cost:.5f} | {remaining:.0f}s left"})
                            yield sse("cost", {"value": round(cost, 5)})
                            yield sse("progress", {"pct": pct})
                            # Kick off background accuracy test
                            run_bg_accuracy(100)
                            last_report = time.time()
                    elapsed = time.time() - t0
                    cost    = eval_cost()
                    # Collect background accuracy if available
                    with _bg_acc_lock:
                        acc = _bg_accuracy["value"]
                    yield sse("log", {"type": "result", "msg": f"Done: {step} steps in {elapsed:.2f}s"})
                    yield sse("cost", {"value": round(cost, 5)})
                    yield sse("result", {"type": "trained", "steps": step, "elapsed": round(elapsed, 2), "cost": round(cost, 5)})
                    if acc is not None:
                        yield sse("result", {"type": "accuracy", "accuracy": acc, "correct": int(acc * 100), "samples": 100})
                    yield sse("progress", {"pct": 100})

                else:
                    # Multi-instance training
                    yield sse("log", {"type": "init", "msg": f"Training {instances} instances for {minutes} min, lr={lr}"})
                    results_queue  = Queue()
                    instance_steps = [0] * instances
                    instance_costs = [None] * instances

                    def train_instance(instance_id, dur, lr, q):
                        t0   = time.time()
                        step = 0
                        while True:
                            if _stop_training.is_set():
                                break
                            if time.time() - t0 >= dur:
                                break
                            train_step(learning_rate=lr)
                            step += 1
                            if step % 10 == 0:
                                cost = eval_cost()
                                q.put({"instance": instance_id, "step": step, "cost": cost, "elapsed": time.time() - t0})
                        final_cost    = eval_cost()
                        final_elapsed = time.time() - t0
                        q.put({"instance": instance_id, "step": step, "cost": final_cost, "elapsed": final_elapsed, "done": True})

                    threads = []
                    for i in range(instances):
                        t = threading.Thread(target=train_instance, args=(i, duration, lr, results_queue), daemon=True)
                        t.start()
                        threads.append(t)

                    t0           = time.time()
                    last_report  = t0
                    report_every = max(5.0, duration / 20)
                    completed    = 0

                    while completed < instances:
                        if _stop_training.is_set():
                            yield sse("log", {"type": "info", "msg": "Training stopped by user."})
                            break
                        try:
                            result  = results_queue.get(timeout=0.2)
                            inst_id = result["instance"]
                            instance_steps[inst_id] = result["step"]
                            instance_costs[inst_id] = result["cost"]
                            if result.get("done"):
                                completed += 1
                                yield sse("log", {"type": "result", "msg": f"Instance {inst_id+1} done: {result['step']} steps, cost={result['cost']:.5f}"})
                        except Empty:
                            pass

                        elapsed = time.time() - t0
                        if (time.time() - last_report) >= report_every and completed < instances:
                            valid_costs  = [c for c in instance_costs if c is not None]
                            avg_cost     = sum(valid_costs) / len(valid_costs) if valid_costs else 0
                            total_steps  = sum(instance_steps)
                            pct          = min(99, int(elapsed / duration * 100))
                            remaining    = max(0, duration - elapsed)
                            yield sse("log", {"type": "fwd", "msg": f"Steps: {total_steps} | {elapsed:.0f}s/{duration:.0f}s ({pct}%) | avg cost={avg_cost:.5f} | {completed}/{instances} done"})
                            yield sse("cost", {"value": round(avg_cost, 5)})
                            yield sse("progress", {"pct": pct})
                            run_bg_accuracy(100)
                            last_report = time.time()

                    for t in threads:
                        t.join(timeout=1.0)

                    total_steps = sum(instance_steps)
                    valid_costs = [c for c in instance_costs if c is not None]
                    avg_cost    = sum(valid_costs) / len(valid_costs) if valid_costs else 0
                    elapsed     = time.time() - t0
                    with _bg_acc_lock:
                        acc = _bg_accuracy["value"]
                    yield sse("log", {"type": "result", "msg": f"All instances done: {total_steps} total steps in {elapsed:.2f}s"})
                    yield sse("cost", {"value": round(avg_cost, 5)})
                    yield sse("result", {"type": "trained", "steps": total_steps, "elapsed": round(elapsed, 2), "cost": round(avg_cost, 5)})
                    if acc is not None:
                        yield sse("result", {"type": "accuracy", "accuracy": acc, "correct": int(acc * 100), "samples": 100})
                    yield sse("progress", {"pct": 100})

            # /test ──────────────────────────────────────────
            elif action == "/test":
                samples = min(int(parts[1]) if len(parts) > 1 else 100, len(x_test))
                yield sse("log", {"type": "init", "msg": f"Evaluating {samples} test samples..."})
                t0           = time.time()
                correct      = 0
                indices      = random.sample(range(len(x_test)), samples)
                report_every = max(1, samples // 5)
                for i, idx in enumerate(indices):
                    image = preprocess(x_test[idx])
                    label = int(y_test[idx])
                    with nn_lock:
                        for j, val in enumerate(image): nn.setInput(j, val)
                        nn.forwardPropagation()
                        output = list(nn.neurons[-1])
                    pred = output.index(max(output))
                    with img_lock:
                        current_image_state["pixels"]    = [float(v) for v in image]
                        current_image_state["label"]     = label
                        current_image_state["predicted"] = pred
                        current_image_state["mode"]      = "test"
                    if pred == label:
                        correct += 1
                    if (i + 1) % report_every == 0 or i == samples - 1:
                        running_acc = correct / (i + 1)
                        yield sse("log", {"type": "fwd", "msg": f"Sample {i+1}/{samples} | partial acc={running_acc:.4f}"})
                        yield sse("progress", {"pct": int((i + 1) / samples * 100)})
                with img_lock:
                    current_image_state["mode"] = "idle"
                acc     = correct / samples
                elapsed = time.time() - t0
                yield sse("log", {"type": "result", "msg": f"Accuracy: {acc:.4f} ({correct}/{samples}) in {elapsed:.2f}s"})
                yield sse("result", {"type": "accuracy", "accuracy": round(acc, 4), "correct": correct, "samples": samples})

            # /predict ───────────────────────────────────────
            elif action == "/predict":
                if len(parts) < 2:
                    yield sse("error", {"msg": "Usage: /predict path/to/image.png"}); yield sse("done", {}); return
                path = parts[1]
                yield sse("log", {"type": "init", "msg": f"Loading image: {path}"})
                try:
                    pred, output = predict_image(path)
                    conf   = max(output)
                    scores = {str(i): round(output[i], 4) for i in range(10)}
                    yield sse("log", {"type": "result", "msg": f"Prediction: {pred} | Confidence: {conf:.4f}"})
                    yield sse("result", {"type": "prediction", "digit": pred, "confidence": round(conf, 4), "scores": scores})
                except FileNotFoundError:
                    yield sse("error", {"msg": f"File not found: {path}"})

            # /save ──────────────────────────────────────────
            elif action == "/save":
                yield sse("log", {"type": "init", "msg": "Serializing weights and biases..."})
                with nn_lock:
                    session = {
                        "version":      1,
                        "architecture": [len(layer) for layer in nn.neurons],
                        "weights":      [[list(row) for row in layer] for layer in nn.weights if layer],
                        "biases":       [list(b) for b in nn.biases if b],
                    }
                total_params = sum(len(layer) for layer in nn.neurons)
                yield sse("log", {"type": "result", "msg": f"Session ready: {total_params} neurons"})
                yield sse("result", {"type": "save", "session": session})

            else:
                yield sse("error", {"msg": f"Unknown command: {action} — type /help"})

        except ValueError as e:
            yield sse("error", {"msg": f"Invalid argument: {e}"})
            yield sse("crash", {"trace": traceback.format_exc()})
        except Exception as e:
            yield sse("error", {"msg": f"CRASH — {type(e).__name__}: {e}"})
            yield sse("crash", {"trace": traceback.format_exc()})

        yield sse("done", {})

    return Response(stream_with_context(generate()), mimetype="text/event-stream",
                    headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.route("/load_session", methods=["POST"])
def load_session():
    try:
        session = request.json.get("session")
        if not session:
            return jsonify({"ok": False, "msg": "No session data"})
        arch    = session.get("architecture", [])
        weights = session.get("weights", [])
        biases  = session.get("biases", [])
        with nn_lock:
            current = [len(layer) for layer in nn.neurons]
            if arch != current:
                return jsonify({"ok": False, "msg": f"Incompatible architecture: file={arch}, network={current}"})
            for li, layer_w in enumerate(weights):
                for j, row in enumerate(layer_w):
                    for i, w in enumerate(row): nn.weights[li][j][i] = w
            for li, layer_b in enumerate(biases):
                for j, b in enumerate(layer_b): nn.biases[li][j] = b
        return jsonify({"ok": True, "msg": f"Session loaded — architecture {arch}"})
    except Exception as e:
        return jsonify({"ok": False, "msg": f"Error: {e}", "trace": traceback.format_exc()})


@app.route("/snapshot")
def snapshot():
    with nn_lock:
        neurons = [list(layer) for layer in nn.neurons]
        arch    = [len(layer)  for layer in nn.neurons]
    return jsonify({"neurons": neurons, "architecture": arch})


@app.route("/current_image")
def current_image():
    with img_lock:
        state = dict(current_image_state)
    return jsonify({"ok": True, **state})


@app.route("/bg_accuracy")
def bg_accuracy():
    """Return the latest background accuracy result."""
    with _bg_acc_lock:
        return jsonify({"ok": True, "accuracy": _bg_accuracy["value"], "running": _bg_accuracy["running"]})


@app.route("/correct_drawing", methods=["POST"])
def correct_drawing():
    """Backprop on a user drawing with the correct label. Thread-safe."""
    import base64
    from io import BytesIO
    try:
        data        = request.json or {}
        image_data  = data.get("image", "")
        correct_lbl = int(data.get("label", -1))
        lr          = float(data.get("learning_rate", 0.01))

        if correct_lbl < 0 or correct_lbl > 9:
            return jsonify({"ok": False, "msg": "label must be 0-9"})
        if "," in image_data:
            image_data = image_data.split(",", 1)[1]

        img_bytes = base64.b64decode(image_data)
        img  = Image.open(BytesIO(img_bytes)).convert("L").resize((28, 28))
        flat = (np.array(img) / 255.0).flatten()

        with nn_lock:
            for i, val in enumerate(flat): nn.setInput(i, float(val))
            for i in range(10): nn.setExpected(i, 1.0 if i == correct_lbl else 0.0)
            nn.backPropagation(lr)
            nn.forwardPropagation()
            output = list(nn.neurons[-1])
            cost   = nn.costFunction()

        pred   = output.index(max(output))
        conf   = max(output)
        scores = {str(i): round(output[i], 4) for i in range(10)}

        with img_lock:
            current_image_state["pixels"]    = [float(v) for v in flat]
            current_image_state["label"]     = correct_lbl
            current_image_state["predicted"] = pred
            current_image_state["mode"]      = "predict"

        return jsonify({"ok": True, "digit": pred, "confidence": round(conf, 4), "scores": scores, "cost": round(cost, 6)})
    except Exception as e:
        return jsonify({"ok": False, "msg": f"Correction error: {e}", "trace": traceback.format_exc()})


@app.route("/debug")
def debug():
    cost = eval_cost()
    with nn_lock:
        out     = list(nn.neurons[-1])
        exp     = list(nn.expected)
        w_sample = float(nn.weights[0][0][0])
    return jsonify({"neurons_output": out, "expected": exp, "eval_cost": cost, "weights_sample": w_sample})


if __name__ == "__main__":
    print("Starting Flask — reloader disabled, network state will persist across requests.")
    app.run(debug=True, threaded=True, use_reloader=False)
