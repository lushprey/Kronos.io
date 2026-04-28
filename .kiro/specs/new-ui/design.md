# Design Document: kronos.io - Modern Interactive Neural Network Dashboard

## Overview

This design document specifies the technical architecture for transforming **kronos.io** from a terminal-style interface into a modern, videogame-like interactive dashboard. The new UI will provide an educational, visually engaging experience for understanding neural network operations through real-time visualization of neuron activations, interactive controls, and a drawing interface for digit prediction.

### Design Goals

1. **Educational Clarity**: Make neural network operations visible and understandable through intuitive visualizations
2. **Interactive Engagement**: Enable direct manipulation of network elements (dragging neurons, clicking for details, drawing digits)
3. **Real-Time Feedback**: Maintain the existing SSE streaming architecture for live updates during training and testing
4. **Modern Aesthetics**: Create a videogame-like dark theme with smooth animations and high-contrast colors
5. **Minimal Disruption**: Preserve the existing Flask backend and SSE architecture, focusing changes on the frontend

### Key Research Findings

Based on research into neural network visualization best practices:

- **Metaphor-driven design**: Using intuitive visual metaphors (nodes as circles, connections as lines, activation as color intensity) helps users understand abstract concepts ([source](https://cybernative.ai/t/practical-ui-ux-design-for-visualizing-ai-internal-states-in-vr-ar/23077))
- **Drag-and-drop interactions**: Interactive network graphs with draggable nodes significantly improve user engagement and understanding ([source](https://towardsdatascience.com/an-interactive-visualisation-for-your-graph-neural-network-explanations-1ac79d8ddd0a))
- **Canvas-based drawing**: HTML5 canvas provides an effective interface for digit drawing and recognition tasks ([source](https://medium.com/data-science-v2-0/a-convolutional-neural-network-based-digit-recognition-web-app-using-python-and-javascript-part-50334a4ef0ab))
- **Multiple complementary views**: Offering different perspectives (node-link view, detailed information panels) enhances comprehension ([source](https://arxiv.org/html/2411.17849v3))

Content was rephrased for compliance with licensing restrictions.

## Architecture

### System Architecture

The application follows a client-server architecture with real-time streaming:

```
┌─────────────────────────────────────────────────────────┐
│                    Browser (Client)                      │
│  ┌────────────────────────────────────────────────────┐ │
│  │           Main Canvas (Neural Visualizer)          │ │
│  │  - Neuron rendering (points/arrays)                │ │
│  │  - Connection lines                                │ │
│  │  - Drag-and-drop interactions                      │ │
│  │  - Click handlers for details                      │ │
│  └────────────────────────────────────────────────────┘ │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐  │
│  │   Log    │ │ Metrics  │ │ Drawing  │ │ Toolbar  │  │
│  │ Terminal │ │  Panel   │ │  Window  │ │ Controls │  │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘  │
│                                                          │
│  JavaScript Event Loop                                  │
│  - SSE event processing                                 │
│  - Canvas rendering                                     │
│  - User interaction handling                            │
└─────────────────────────────────────────────────────────┘
                          │
                    SSE Stream (text/event-stream)
                          │
┌─────────────────────────────────────────────────────────┐
│                  Flask Backend (Server)                  │
│  ┌────────────────────────────────────────────────────┐ │
│  │              Existing Routes                        │ │
│  │  /command (POST) → SSE stream                      │ │
│  │  /snapshot (GET) → neuron activations JSON         │ │
│  │  /load_session (POST) → restore weights            │ │
│  └────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────┐ │
│  │         NeuralNetworkClass (unchanged)             │ │
│  │  - Forward propagation                             │ │
│  │  - Backpropagation                                 │ │
│  │  - Weight/bias management                          │ │
│  └────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

### Technology Stack

**Frontend:**
- HTML5 Canvas API for neural network visualization and drawing interface
- Vanilla JavaScript (no framework dependencies to maintain simplicity)
- CSS3 for styling and animations
- Server-Sent Events (SSE) for real-time updates

**Backend (unchanged):**
- Flask web framework
- Custom NeuralNetworkClass implementation
- TensorFlow/Keras for MNIST dataset loading
- PIL for image processing

### Component Hierarchy

```
Application Root
├── Toolbar (persistent, top/side)
│   ├── Panel Toggle Buttons
│   ├── Training Controls
│   └── Session Management
├── Neural Visualizer (main canvas, full-screen)
│   ├── Layer Renderer
│   │   ├── Neuron Point Renderer (≤50 neurons)
│   │   └── Neuron Array Renderer (>50 neurons)
│   ├── Connection Line Renderer
│   ├── Interaction Handler
│   │   ├── Drag Controller
│   │   ├── Click Handler
│   │   └── Hover Tooltip
│   └── Animation Controller
├── Log Terminal Panel (toggleable)
│   ├── Command Input
│   ├── Log Display
│   └── History Manager
├── Metrics Panel (toggleable)
│   └── Metric Cards (steps, accuracy, prediction, confidence, cost)
└── Drawing Window Panel (toggleable)
    ├── Drawing Canvas
    ├── Control Buttons (Predict, Clear)
    └── Result Display
```

## Components and Interfaces

### 1. Neural Visualizer Component

**Purpose**: Main visualization canvas displaying the neural network structure and real-time activations.

**State:**
```javascript
{
  neurons: number[][], // [layer][neuron_index] = activation_value
  architecture: number[], // [layer] = neuron_count
  neuronPositions: Map<string, {x, y}>, // "layer:index" → {x, y}
  neuronNames: Map<string, string>, // "layer:index" → custom_name
  selectedNeuron: {layer, index} | null,
  hoveredNeuron: {layer, index} | null,
  isDragging: boolean,
  dragTarget: {layer, index} | null
}
```

**Key Methods:**
- `renderNetwork()`: Main rendering loop
- `renderNeuronPoint(layer, index, x, y, activation)`: Draw individual neuron
- `renderNeuronArray(layer, x, y, activations)`: Draw grouped neuron array
- `renderConnections(fromLayer, toLayer, opacity)`: Draw connection lines
- `handleMouseDown(x, y)`: Start drag or selection
- `handleMouseMove(x, y)`: Update drag position or hover state
- `handleMouseUp()`: Complete drag or trigger click action
- `handleClick(layer, index)`: Show neuron details
- `updateActivations(neurons)`: Refresh visualization with new data
- `calculateNeuronPosition(layer, index)`: Compute default layout position
- `getNeuronAtPosition(x, y)`: Hit detection for mouse interactions

**Rendering Strategy:**

For layers with ≤50 neurons:
- Render each neuron as an individual circle (Neuron_Point)
- Radius: 8-12px depending on available space
- Color: Grayscale gradient from dark (0.0) to white (1.0)
- Position: Evenly distributed vertically within layer column

For layers with >50 neurons:
- Render as a compact vertical array (Neuron_Array)
- Display format: `{0000...0000}` with digits representing activation buckets
- Each digit represents activation level: 0 (dark) to 9 (bright)
- Position: Centered in layer column

Connection lines:
- Default opacity: 0.05-0.1 (very subtle)
- Selected opacity: 0.4-0.6 (highlighted when neuron selected)
- Color: Gray (weight=0), Orange (weight<0), Light blue (weight>0)
- Line width: 0.5-1px

### 2. Toolbar Component

**Purpose**: Persistent navigation and control interface.

**State:**
```javascript
{
  activePanel: 'log' | 'metrics' | 'drawing' | null,
  isTraining: boolean,
  trainingProgress: number // 0-100
}
```

**UI Elements:**
- Toggle buttons for each panel (Log, Metrics, Drawing)
- Training control button (Start/Stop)
- Session management buttons (Save, Load)
- Status indicator (idle/busy/error)

**Key Methods:**
- `togglePanel(panelName)`: Show/hide panel
- `startTraining()`: Show training configuration dialog
- `stopTraining()`: Send stop signal to backend
- `saveSession()`: Trigger /save command
- `loadSession()`: Open file picker and load session

### 3. Log Terminal Panel

**Purpose**: Command execution and log display, maintaining compatibility with existing terminal interface.

**State:**
```javascript
{
  logs: Array<{timestamp, type, message}>,
  commandHistory: string[],
  historyIndex: number,
  currentCommand: string,
  isProcessing: boolean
}
```

**Key Methods:**
- `executeCommand(cmd)`: Send command to /command endpoint
- `appendLog(type, message)`: Add log entry
- `handleSSEEvent(event)`: Process incoming SSE events
- `navigateHistory(direction)`: Arrow key navigation
- `clearLogs()`: Clear display

**SSE Event Handlers:**
- `log`: Append to log display
- `cost`: Update cost metric
- `progress`: Update progress bar
- `result`: Update metrics and log result
- `error`: Display error message
- `crash`: Display traceback
- `done`: Mark command complete

### 4. Metrics Panel

**Purpose**: Real-time display of training and prediction metrics.

**State:**
```javascript
{
  steps: number,
  accuracy: number | null,
  prediction: number | null,
  confidence: number | null,
  cost: number | null
}
```

**UI Layout:**
- Grid of metric cards
- Each card shows: label, value, unit
- Color-coded values (green for good, amber for neutral, red for poor)
- Smooth number transitions using CSS animations

**Key Methods:**
- `updateMetric(name, value)`: Update single metric
- `updateFromSSE(event)`: Process SSE result events
- `formatValue(name, value)`: Format display (percentages, decimals, etc.)

### 5. Drawing Window Component

**Purpose**: Interactive canvas for drawing digits and triggering predictions.

**State:**
```javascript
{
  isDrawing: boolean,
  lastX: number,
  lastY: number,
  prediction: {digit: number, confidence: number} | null
}
```

**Key Methods:**
- `handleMouseDown(x, y)`: Start drawing stroke
- `handleMouseMove(x, y)`: Continue drawing stroke
- `handleMouseUp()`: End drawing stroke
- `clearCanvas()`: Erase drawing
- `predict()`: Convert canvas to 28x28 image and send to backend
- `canvasToImage()`: Extract and preprocess canvas data

**Drawing Implementation:**
- Canvas size: 280x280px (10x MNIST resolution for better drawing)
- Brush: Black stroke on white background
- Line width: 20-25px (thick enough for finger/mouse drawing)
- Smoothing: Use quadratic curves for smoother lines

**Prediction Flow:**
1. User clicks "Predict" button
2. Extract canvas image data
3. Resize to 28x28 grayscale using bilinear interpolation
4. Invert colors (white background → black, black stroke → white)
5. Send as base64-encoded PNG to new `/predict_canvas` endpoint
6. Display result in Drawing Window and update Metrics Panel

### 6. Training Controller

**Purpose**: UI controls for configuring and managing training operations.

**State:**
```javascript
{
  isTraining: boolean,
  duration: number, // minutes
  learningRate: number,
  progress: number // 0-100
}
```

**UI Flow:**
1. User clicks "Start Training" in Toolbar
2. Modal dialog appears with configuration inputs:
   - Duration slider (1-60 minutes)
   - Learning rate input (0.001-0.1)
   - Batch size (fixed at 10, displayed but not editable)
3. User clicks "Start" → execute `/train` command
4. Button changes to "Stop Training"
5. Progress bar shows training progress
6. User can click "Stop Training" to halt (requires backend support)

**Key Methods:**
- `showConfigDialog()`: Display training configuration modal
- `startTraining(duration, lr)`: Execute training command
- `stopTraining()`: Send stop signal (future enhancement)
- `updateProgress(pct)`: Update progress bar

### 7. Session Manager

**Purpose**: Save and load network state (weights, biases, architecture).

**Key Methods:**
- `saveSession()`: Trigger `/save` command, download JSON file
- `loadSession(file)`: Upload JSON file to `/load_session` endpoint
- `validateSession(data)`: Check architecture compatibility
- `downloadJSON(data, filename)`: Trigger browser download

**Session File Format (unchanged):**
```json
{
  "version": 1,
  "architecture": [784, 64, 32, 10],
  "weights": [[[...]], [[...]], [[...]]],
  "biases": [[...], [...], [...]]
}
```

## Data Models

### Neuron Activation Data

Retrieved from `/snapshot` endpoint after each forward propagation:

```typescript
interface SnapshotResponse {
  neurons: number[][];      // [layer][neuron_index] = activation
  architecture: number[];   // [layer] = neuron_count
}
```

### Neuron Position Data

Stored client-side for drag-and-drop functionality:

```typescript
interface NeuronPosition {
  layer: number;
  index: number;
  x: number;
  y: number;
  isArray: boolean;  // true if part of Neuron_Array
}
```

### Neuron Metadata

Stored client-side for custom naming:

```typescript
interface NeuronMetadata {
  layer: number;
  index: number;
  customName: string | null;
  isExpanded: boolean;  // for Neuron_Arrays
}
```

### SSE Event Types

Events streamed from `/command` endpoint:

```typescript
type SSEEvent = 
  | { event: 'log', data: { type: string, msg: string } }
  | { event: 'cost', data: { value: number } }
  | { event: 'progress', data: { pct: number } }
  | { event: 'result', data: TrainResult | TestResult | PredictResult | SaveResult }
  | { event: 'error', data: { msg: string } }
  | { event: 'crash', data: { trace: string } }
  | { event: 'done', data: {} };

interface TrainResult {
  type: 'trained';
  steps: number;
  elapsed: number;
  cost: number;
}

interface TestResult {
  type: 'accuracy';
  accuracy: number;
  correct: number;
  samples: number;
}

interface PredictResult {
  type: 'prediction';
  digit: number;
  confidence: number;
  scores: { [digit: string]: number };
}

interface SaveResult {
  type: 'save';
  session: SessionData;
}
```

### Weight Data

Retrieved from backend via `/weights` endpoint for connection visualization:

```typescript
interface WeightResponse {
  ok: boolean;
  layer?: number;           // Present if single layer requested
  weights: number[][][];    // [layer][to_neuron][from_neuron] or single layer
  biases: number[][];       // [layer][neuron] or single layer
  msg?: string;             // Error message if ok=false
}
```

**Usage Strategy:**
- Fetch weights on-demand when user selects a neuron
- Cache weight data client-side to minimize requests
- Use layer-specific requests to reduce payload size
- Apply weight-based coloring to connection lines

## Error Handling

### Frontend Error Handling

**Network Errors:**
- SSE connection failure: Display error in Log Terminal, show reconnect button
- HTTP request timeout: Show timeout message, allow retry
- Invalid JSON response: Log error, display user-friendly message

**User Input Errors:**
- Invalid training parameters: Validate before sending, show inline error messages
- Invalid session file: Check architecture compatibility, show detailed error
- Drawing canvas errors: Gracefully handle canvas API failures

**State Errors:**
- Neuron position conflicts: Recalculate layout on resize
- Missing activation data: Display placeholder or previous values
- Concurrent operations: Disable controls during processing

### Backend Error Handling (unchanged)

The existing Flask backend already handles:
- Command parsing errors → `error` SSE event
- Training/testing exceptions → `crash` SSE event with traceback
- Session loading errors → JSON response with error details

### Error Recovery Strategies

1. **Automatic retry**: For transient network errors (max 3 attempts)
2. **Graceful degradation**: Show last known state if updates fail
3. **User notification**: Clear error messages with actionable guidance
4. **State preservation**: Maintain UI state across errors when possible

## Testing Strategy

### Unit Testing

**Frontend Components:**
- Neuron position calculation logic
- Canvas rendering functions (mock Canvas API)
- SSE event parsing and handling
- User input validation
- Session file validation
- Drawing canvas image conversion

**Test Framework**: Jest with jsdom for DOM manipulation testing

**Example Tests:**
- `calculateNeuronPosition()` returns correct coordinates for various layer sizes
- `renderNeuronPoint()` applies correct color for activation values 0.0, 0.5, 1.0
- `renderNeuronArray()` formats digit string correctly for 784-neuron layer
- `handleSSEEvent()` updates state correctly for each event type
- `canvasToImage()` produces 28x28 grayscale array
- `validateSession()` rejects incompatible architectures

### Integration Testing

**Frontend-Backend Integration:**
- SSE stream processing end-to-end
- Command execution flow (/train, /test, /predict)
- Session save/load round-trip
- Snapshot endpoint polling
- Drawing canvas prediction flow

**Test Approach**: Use Flask test client with mock neural network

**Example Tests:**
- Execute `/train 1` command, verify SSE events received in correct order
- Save session, load session, verify weights unchanged
- Draw digit on canvas, submit prediction, verify result displayed
- Poll `/snapshot` during training, verify activations update

### End-to-End Testing

**User Workflows:**
- Complete training session with visualization updates
- Draw digit and get prediction
- Save and restore session
- Navigate between panels
- Drag neurons and view details

**Test Framework**: Playwright or Cypress for browser automation

**Example Tests:**
- User starts training, sees neuron activations update in real-time
- User draws "7" on canvas, clicks Predict, sees correct prediction
- User drags neuron, position persists across panel toggles
- User clicks neuron, sees detail modal with correct information

### Visual Regression Testing

**Approach**: Capture screenshots of key UI states, compare against baselines

**Key States:**
- Initial load (idle state)
- Training in progress (50% complete)
- All panels open simultaneously
- Neuron detail modal displayed
- Error state (connection failed)

**Tool**: Percy or Chromatic for visual diff detection

### Performance Testing

**Metrics to Monitor:**
- Canvas rendering frame rate (target: 60 FPS)
- SSE event processing latency (target: <50ms)
- Memory usage during long training sessions (target: <200MB)
- Initial page load time (target: <2s)

**Test Scenarios:**
- Render 784-neuron input layer as array
- Process 100 SSE events in rapid succession
- Drag neuron with 50+ connection lines
- Run 60-minute training session

**Tools**: Chrome DevTools Performance profiler, Lighthouse

### Accessibility Testing

**Requirements:**
- Keyboard navigation for all controls
- Screen reader compatibility for metrics and logs
- Sufficient color contrast (WCAG AA)
- Focus indicators on interactive elements

**Manual Testing Required:**
- Test with screen reader (NVDA/JAWS)
- Keyboard-only navigation
- High contrast mode compatibility

Note: Full WCAG compliance validation requires manual testing with assistive technologies and expert accessibility review.

## Implementation Notes

### Phase 1: Core Visualization (Priority 1)
- Implement Neural Visualizer canvas with basic rendering
- Neuron Point rendering for small layers
- Neuron Array rendering for large layers
- Connection line rendering (default opacity)
- Basic layout algorithm
- Integration with existing `/snapshot` endpoint

### Phase 2: Interactivity (Priority 2)
- Drag-and-drop for neurons
- Click handlers for neuron details
- Hover tooltips
- Custom neuron naming
- Connection highlighting on selection

### Phase 3: Panels and Controls (Priority 3)
- Toolbar implementation
- Log Terminal panel (migrate existing terminal)
- Metrics Panel
- Panel toggle functionality
- Responsive layout

### Phase 4: Drawing Interface (Priority 4)
- Drawing Window canvas
- Mouse/touch drawing implementation
- Canvas-to-image conversion
- New `/predict_canvas` backend endpoint
- Prediction result display

### Phase 5: Training Controls (Priority 5)
- Training configuration dialog
- Start/Stop training buttons
- Progress visualization
- Real-time activation updates during training

### Phase 6: Polish and Optimization (Priority 6)
- Animations and transitions
- Performance optimization
- Error handling refinement
- Visual regression testing
- Accessibility improvements

### Backend Changes Required

**New Endpoint 1: Canvas Prediction**
```python
@app.route("/predict_canvas", methods=["POST"])
def predict_canvas():
    """Accept base64-encoded PNG from drawing canvas."""
    import base64
    from io import BytesIO
    
    image_data = request.json.get("image")
    # Remove data URL prefix if present
    if "," in image_data:
        image_data = image_data.split(",")[1]
    
    # Decode base64 to image
    img_bytes = base64.b64decode(image_data)
    img = Image.open(BytesIO(img_bytes)).convert("L").resize((28, 28))
    
    # Convert to numpy array and normalize
    flat = (np.array(img) / 255.0).flatten()
    
    # Run prediction
    for i, val in enumerate(flat):
        nn.setInput(i, val)
    nn.forwardPropagation()
    output = nn.neurons[-1]
    pred = output.index(max(output))
    conf = max(output)
    scores = {str(i): round(output[i], 4) for i in range(10)}
    
    return jsonify({
        "ok": True,
        "digit": pred,
        "confidence": round(conf, 4),
        "scores": scores
    })
```

**New Endpoint 2: Weight Data (for connection visualization)**
```python
@app.route("/weights", methods=["GET"])
def get_weights():
    """Return weight matrices for connection visualization."""
    layer = request.args.get("layer", type=int)
    
    if layer is not None:
        # Return weights for specific layer
        if 0 <= layer < len(nn.weights) and nn.weights[layer]:
            return jsonify({
                "ok": True,
                "layer": layer,
                "weights": [[float(w) for w in row] for row in nn.weights[layer]],
                "biases": [float(b) for b in nn.biases[layer]] if nn.biases[layer] else []
            })
        else:
            return jsonify({"ok": False, "msg": f"Invalid layer: {layer}"})
    else:
        # Return all weights (may be large)
        return jsonify({
            "ok": True,
            "weights": [[[float(w) for w in row] for row in layer] for layer in nn.weights if layer],
            "biases": [[float(b) for b in layer] for layer in nn.biases if layer]
        })
```

**New Route: Dashboard Page**
```python
@app.route("/dashboard")
def dashboard():
    """Serve the new kronos.io dashboard UI."""
    return render_template("dashboard.html")
```

### Browser Compatibility

**Target Browsers:**
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

**Required APIs:**
- Canvas 2D Context
- Server-Sent Events (EventSource)
- Fetch API
- File API (for session load)
- Blob/URL.createObjectURL (for session save)

**Fallbacks:**
- No SSE support: Display error message, suggest modern browser
- No Canvas support: Display error message (extremely rare)

### Performance Considerations

**Canvas Rendering Optimization:**
- Use `requestAnimationFrame` for smooth animations
- Implement dirty rectangle tracking (only redraw changed regions)
- Batch connection line rendering
- Use off-screen canvas for complex rendering

**Memory Management:**
- Limit log history to 1000 entries
- Clear old SSE event listeners
- Dispose of canvas contexts when panels close

**Network Optimization:**
- Debounce `/snapshot` polling (max 10 requests/second)
- Compress session JSON before download
- Use efficient SSE event parsing (avoid repeated JSON.parse)

### Accessibility Considerations

**Keyboard Navigation:**
- Tab order: Toolbar → Panels → Canvas
- Enter/Space to activate buttons
- Arrow keys for neuron selection in canvas
- Escape to close modals/panels

**Screen Reader Support:**
- ARIA labels for all interactive elements
- ARIA live regions for log updates and metrics
- Alt text for visual elements
- Semantic HTML structure

**Visual Accessibility:**
- High contrast mode support
- Configurable color schemes (future enhancement)
- Minimum 4.5:1 contrast ratio for text
- Focus indicators with 3:1 contrast

**Motor Accessibility:**
- Large click targets (minimum 44x44px)
- Drag-and-drop alternatives (keyboard-based positioning)
- Adjustable drawing brush size

## Correctness Properties

Property-based testing is not applicable to this feature. This feature primarily involves:
- UI rendering and layout (Neural Visualizer canvas, panels, toolbar)
- Interactive visual components (drag-and-drop, click handlers, drawing canvas)
- DOM manipulation and styling
- Animation and visual feedback

These are best validated through:
- **Snapshot tests** for UI component rendering
- **Visual regression tests** for layout and styling consistency
- **Integration tests** for user interaction flows
- **End-to-end tests** for complete user workflows
- **Manual accessibility testing** with assistive technologies

The Testing Strategy section above specifies comprehensive testing approaches appropriate for UI features, including unit tests for logic components (position calculations, event parsing), integration tests for frontend-backend communication, and E2E tests for user workflows.

