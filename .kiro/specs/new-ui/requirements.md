# Requirements Document

## Introduction

This document specifies requirements for a modern, videogame-like dashboard UI for **kronos.io**, an MNIST digit classifier application. The new UI aims to simplify the current terminal-style interface while providing an interactive, educational visualization of neural network operations. The target audience is anyone interested in learning how neural networks work, regardless of technical background.

## Glossary

- **Neural_Visualizer**: The main interactive canvas component that displays the neural network structure and neuron activations
- **Neuron_Point**: A visual representation of an individual neuron displayed as a circle with color intensity representing activation value (0.0 = dark, 1.0 = white)
- **Neuron_Array**: A visual representation of multiple neurons grouped together, displayed as a vertical array within curly braces {0000...0000}
- **Connection_Line**: A visual line connecting neurons between layers, representing weights
- **Log_Terminal**: A panel displaying command execution logs and system messages
- **Metrics_Panel**: A panel displaying real-time training and prediction metrics
- **Drawing_Window**: An interactive canvas where users can draw digits for prediction
- **Toolbar**: A navigation component providing access to different panels and controls
- **Training_Controller**: UI controls for starting and stopping training operations
- **Session_Manager**: UI controls for saving and loading network sessions

## Requirements

### Requirement 1: Interactive Neural Network Visualization

**User Story:** As a learner, I want to see an interactive visualization of the neural network, so that I can understand how neurons activate and connect.

#### Acceptance Criteria

1. THE Neural_Visualizer SHALL occupy the main window area of the application
2. WHEN a layer contains 50 or fewer neurons, THE Neural_Visualizer SHALL display each neuron as an individual Neuron_Point
3. WHEN a layer contains more than 50 neurons, THE Neural_Visualizer SHALL display neurons as a Neuron_Array
4. THE Neural_Visualizer SHALL update neuron activation values in real-time during forward propagation
5. THE Neural_Visualizer SHALL display Connection_Lines between all neurons in adjacent layers with low opacity (0.1 or less)

### Requirement 2: Individual Neuron Visualization

**User Story:** As a learner, I want to see individual neurons as colored circles, so that I can understand their activation states.

#### Acceptance Criteria

1. WHEN a neuron has activation value 0.0, THE Neuron_Point SHALL be displayed as a dark circle
2. WHEN a neuron has activation value 1.0, THE Neuron_Point SHALL be displayed as a white circle
3. WHEN a neuron has activation value between 0.0 and 1.0, THE Neuron_Point SHALL be displayed with proportional grayscale intensity
4. THE Neuron_Point SHALL be draggable by the user to reposition it on the canvas
5. WHEN a Neuron_Point is clicked, THE Neural_Visualizer SHALL display detailed information about that neuron
6. THE Neural_Visualizer SHALL allow users to assign custom names to individual Neuron_Points

### Requirement 3: Neuron Array Visualization

**User Story:** As a learner, I want large layers to be displayed as compact arrays, so that I can view the entire network structure without clutter.

#### Acceptance Criteria

1. THE Neuron_Array SHALL be displayed as a vertical arrangement of digits within curly braces (e.g., {0000...0000})
2. THE Neuron_Array SHALL be draggable by the user to reposition it on the canvas
3. WHEN a Neuron_Array is clicked, THE Neural_Visualizer SHALL display summary information about the array
4. THE Neural_Visualizer SHALL allow users to expand a Neuron_Array to view and interact with individual neurons
5. THE Neural_Visualizer SHALL allow users to assign custom names to Neuron_Arrays
6. WHEN viewing individual neurons within an array, THE Neural_Visualizer SHALL allow users to assign custom names to those neurons

### Requirement 4: Connection Weight Visualization

**User Story:** As a learner, I want to see connection weights between neurons, so that I can understand how information flows through the network.

#### Acceptance Criteria

1. WHEN a Neuron_Point or Neuron_Array is clicked, THE Neural_Visualizer SHALL increase the opacity of all Connection_Lines connected to that neuron or array
2. WHEN a connection weight equals 0.0, THE Connection_Line SHALL be displayed in gray
3. WHEN a connection weight is negative, THE Connection_Line SHALL be displayed in orange with intensity proportional to the absolute weight value
4. WHEN a connection weight is positive, THE Connection_Line SHALL be displayed in light blue with intensity proportional to the weight value
5. THE Connection_Line color gradient SHALL represent weight magnitude (larger absolute values have higher color intensity)

### Requirement 5: Log Terminal Panel

**User Story:** As a user, I want to execute commands and view logs, so that I can control the neural network and monitor its operations.

#### Acceptance Criteria

1. THE Toolbar SHALL provide a control to open and close the Log_Terminal panel
2. THE Log_Terminal SHALL accept the same commands as the current terminal interface (/train, /test, /predict, /save, /help, /clear)
3. THE Log_Terminal SHALL display command execution logs with timestamps and message types
4. THE Log_Terminal SHALL display real-time streaming updates during long-running operations
5. THE Log_Terminal SHALL maintain command history accessible via arrow keys

### Requirement 6: Metrics Panel

**User Story:** As a user, I want to view training and prediction metrics, so that I can monitor network performance.

#### Acceptance Criteria

1. THE Toolbar SHALL provide a control to open and close the Metrics_Panel
2. THE Metrics_Panel SHALL display the current step count
3. THE Metrics_Panel SHALL display the current accuracy percentage
4. THE Metrics_Panel SHALL display the most recent prediction digit
5. THE Metrics_Panel SHALL display the most recent prediction confidence percentage
6. THE Metrics_Panel SHALL display the current cost (MSE) value
7. THE Metrics_Panel SHALL update all metrics in real-time during training and testing operations

### Requirement 7: Drawing Window for Predictions

**User Story:** As a user, I want to draw digits and get predictions, so that I can test the neural network interactively.

#### Acceptance Criteria

1. THE Toolbar SHALL provide a control to open and close the Drawing_Window
2. THE Drawing_Window SHALL provide a canvas where users can draw using mouse or touch input
3. THE Drawing_Window SHALL provide a "Predict" button that submits the drawn image to the neural network
4. WHEN the "Predict" button is clicked, THE Drawing_Window SHALL convert the drawn image to 28x28 grayscale format
5. WHEN the "Predict" button is clicked, THE Neural_Visualizer SHALL perform forward propagation and display the prediction result
6. THE Drawing_Window SHALL provide a "Clear" button that erases the current drawing
7. THE Drawing_Window SHALL display the prediction result (digit and confidence) after prediction completes

### Requirement 8: Training Controller

**User Story:** As a user, I want to start and stop training easily, so that I can control the training process without typing commands.

#### Acceptance Criteria

1. THE Toolbar SHALL provide a "Start Training" button
2. WHEN the "Start Training" button is clicked, THE Training_Controller SHALL display a dialog to configure training parameters (duration in minutes, learning rate)
3. WHEN training starts, THE "Start Training" button SHALL change to a "Stop Training" button
4. WHEN the "Stop Training" button is clicked, THE Training_Controller SHALL halt the training process immediately
5. WHILE training is active, THE Neural_Visualizer SHALL update neuron activations in real-time
6. WHILE training is active, THE Metrics_Panel SHALL update cost and step count in real-time

### Requirement 9: Session Management

**User Story:** As a user, I want to save and load network sessions, so that I can preserve my training progress.

#### Acceptance Criteria

1. THE Toolbar SHALL provide a "Save Session" button
2. WHEN the "Save Session" button is clicked, THE Session_Manager SHALL serialize the current network weights and biases to a JSON file
3. WHEN the "Save Session" button is clicked, THE Session_Manager SHALL trigger a browser download of the session file
4. THE Toolbar SHALL provide a "Load Session" button
5. WHEN the "Load Session" button is clicked, THE Session_Manager SHALL open a file picker dialog
6. WHEN a valid session file is selected, THE Session_Manager SHALL restore network weights and biases from the file
7. WHEN a session file with incompatible architecture is selected, THE Session_Manager SHALL display an error message

### Requirement 10: Responsive Layout and Toolbar

**User Story:** As a user, I want a clean interface with easy access to all features, so that I can focus on learning without distraction.

#### Acceptance Criteria

1. THE application SHALL display the Neural_Visualizer as the primary full-screen component
2. THE Toolbar SHALL be positioned at the top or side of the application
3. THE Toolbar SHALL provide clearly labeled buttons for: Log_Terminal, Metrics_Panel, Drawing_Window, Training_Controller, and Session_Manager
4. WHEN a panel is opened, THE Neural_Visualizer SHALL resize to accommodate the panel without obscuring the network visualization
5. THE application SHALL maintain a modern, videogame-like aesthetic with smooth animations and transitions
6. THE application SHALL use a dark theme with high-contrast colors for readability

### Requirement 11: Real-Time Updates via SSE

**User Story:** As a user, I want to see live updates during training and testing, so that I can monitor progress without blocking the interface.

#### Acceptance Criteria

1. THE application SHALL maintain the existing SSE (Server-Sent Events) streaming architecture from the Flask backend
2. WHEN a command is executed, THE application SHALL receive and process SSE events (log, cost, progress, result, error, crash, done)
3. THE Neural_Visualizer SHALL request updated neuron activations via the /snapshot endpoint after each forward propagation
4. THE application SHALL update all UI components (Neural_Visualizer, Log_Terminal, Metrics_Panel) in real-time as SSE events are received
5. THE application SHALL display a loading or busy indicator during long-running operations

### Requirement 12: Neuron Information Display

**User Story:** As a learner, I want to view detailed information about neurons, so that I can understand their role in the network.

#### Acceptance Criteria

1. WHEN a Neuron_Point is clicked, THE Neural_Visualizer SHALL display a tooltip or modal with neuron details
2. THE neuron information display SHALL show the neuron's current activation value
3. THE neuron information display SHALL show the neuron's layer index and position within the layer
4. THE neuron information display SHALL show the neuron's custom name if one has been assigned
5. THE neuron information display SHALL provide an input field to assign or edit the neuron's custom name
6. WHEN a Neuron_Array is clicked, THE Neural_Visualizer SHALL display summary statistics (min, max, average activation) for the array
