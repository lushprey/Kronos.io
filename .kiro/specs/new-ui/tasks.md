# Implementation Plan: kronos.io - Modern Interactive Neural Network Dashboard

## Overview

This implementation plan transforms **kronos.io** from a terminal-style interface into a modern, videogame-like interactive dashboard. The implementation focuses on frontend development using HTML5 Canvas, vanilla JavaScript, and CSS3, while preserving the existing Flask backend and SSE streaming architecture. The backend changes are minimal (one new endpoint for canvas-based predictions).

## Tasks

- [x] 1. Set up project structure and core HTML/CSS framework
  - Create new `templates/dashboard.html` as the main UI file
  - Set page title to "kronos.io - Neural Network Visualizer"
  - Add header/logo with "kronos.io" branding
  - Set up CSS variables for the videogame-like dark theme (colors, borders, backgrounds)
  - Implement base grid layout: Toolbar (top/side), Neural Visualizer (main canvas), toggleable panels
  - Add Google Fonts imports (JetBrains Mono, Orbitron) for modern aesthetic
  - _Requirements: 10.1, 10.2, 10.6_

- [x] 2. Implement Neural Visualizer core rendering
  - [x] 2.1 Create canvas element and initialize 2D rendering context
    - Set up canvas resize handler using ResizeObserver
    - Implement `renderNetwork()` main rendering loop
    - Create state management for neuron positions and activations
    - _Requirements: 1.1, 1.4_
  
  - [x] 2.2 Implement Neuron Point rendering for small layers (≤50 neurons)
    - Write `renderNeuronPoint(layer, index, x, y, activation)` function
    - Apply grayscale color gradient based on activation value (0.0=dark, 1.0=white)
    - Calculate default positions using vertical distribution algorithm
    - _Requirements: 1.2, 2.1, 2.2, 2.3_
  
  - [x] 2.3 Implement Neuron Array rendering for large layers (>50 neurons)
    - Write `renderNeuronArray(layer, x, y, activations)` function
    - Format display as vertical digit string within curly braces `{0000...0000}`
    - Map activation values to digit buckets (0=dark to 9=bright)
    - _Requirements: 1.3, 3.1_
  
  - [x] 2.4 Implement connection line rendering between layers
    - Write `renderConnections(fromLayer, toLayer, opacity)` function
    - Draw lines between all neurons in adjacent layers
    - Set default opacity to 0.05-0.1 for subtle appearance
    - Use gray color for default state
    - _Requirements: 1.5, 4.2_
  
  - [x] 2.5 Integrate with `/snapshot` endpoint for real-time activation updates
    - Write `refreshViz()` function to fetch neuron activations
    - Parse JSON response and update canvas state
    - Call `drawViz()` to re-render with new activations
    - _Requirements: 1.4, 11.3_

- [x] 3. Implement interactive features for Neural Visualizer
  - [x] 3.1 Add drag-and-drop functionality for neurons
    - Implement `handleMouseDown(x, y)` to detect neuron selection
    - Implement `handleMouseMove(x, y)` to update drag position
    - Implement `handleMouseUp()` to complete drag operation
    - Store custom positions in `neuronPositions` Map
    - _Requirements: 2.4, 3.2_
  
  - [x] 3.2 Add click handlers for neuron details display
    - Implement `handleClick(layer, index)` to show neuron information
    - Create modal or tooltip UI for displaying neuron details
    - Show activation value, layer index, position within layer
    - _Requirements: 2.5, 12.1, 12.2, 12.3_
  
  - [x] 3.3 Implement custom neuron naming feature
    - Add input field in neuron detail modal for custom names
    - Store custom names in `neuronNames` Map (key: "layer:index")
    - Display custom names in tooltips and detail views
    - _Requirements: 2.6, 3.5, 3.6, 12.4, 12.5_
  
  - [x] 3.4 Add hover tooltips for neurons
    - Implement `getNeuronAtPosition(x, y)` for hit detection
    - Show tooltip on hover with neuron information
    - Position tooltip near cursor without obscuring neuron
    - _Requirements: 2.5, 12.1_
  
  - [x] 3.5 Implement connection highlighting on neuron selection
    - Fetch weight data from `/weights` endpoint for selected neuron's layer
    - Increase connection line opacity when neuron is selected
    - Apply weight-based coloring: gray (0), orange (negative), light blue (positive)
    - Update `renderConnections()` to accept selected neuron and weights parameters
    - Cache weight data to avoid repeated fetches
    - _Requirements: 4.1, 4.3, 4.4, 4.5_
  
  - [x] 3.6 Add Neuron Array expansion feature
    - Implement click handler to expand array into individual neurons
    - Show summary statistics (min, max, average) for collapsed arrays
    - Allow interaction with individual neurons when expanded
    - _Requirements: 3.3, 3.4, 12.6_

- [x] 4. Checkpoint - Ensure Neural Visualizer works correctly
  - Ensure all tests pass, ask the user if questions arise.

- [x] 5. Implement Toolbar component
  - [x] 5.1 Create Toolbar HTML structure and styling
    - Position toolbar at top or side of application
    - Add toggle buttons for Log Terminal, Metrics Panel, Drawing Window
    - Add Training Control buttons (Start/Stop)
    - Add Session Management buttons (Save/Load)
    - _Requirements: 10.2, 10.3_
  
  - [x] 5.2 Implement panel toggle functionality
    - Write `togglePanel(panelName)` function
    - Show/hide panels with smooth CSS transitions
    - Resize Neural Visualizer to accommodate open panels
    - Track active panel in state
    - _Requirements: 5.1, 6.1, 7.1, 10.4_
  
  - [x] 5.3 Add status indicator to Toolbar
    - Display current status: idle/busy/error
    - Show animated indicator during processing
    - Update status based on SSE events
    - _Requirements: 11.5_

- [x] 6. Implement Log Terminal panel
  - [x] 6.1 Create Log Terminal HTML structure and styling
    - Create scrollable log display area
    - Add command input field at bottom
    - Style log entries with timestamps and message types
    - _Requirements: 5.1, 5.3_
  
  - [x] 6.2 Implement command execution via `/command` endpoint
    - Write `executeCommand(cmd)` function to POST to `/command`
    - Set up EventSource for SSE stream processing
    - Handle all command types: /train, /test, /predict, /save, /help, /clear
    - _Requirements: 5.2, 11.2_
  
  - [x] 6.3 Implement SSE event handlers
    - Write handlers for: log, cost, progress, result, error, crash, done events
    - Append log entries with appropriate styling
    - Update metrics and progress indicators
    - Handle error and crash events with detailed display
    - _Requirements: 5.4, 11.2, 11.4_
  
  - [x] 6.4 Add command history navigation
    - Store command history in array (max 30 entries)
    - Implement arrow key navigation (up/down)
    - Display history in sidebar for quick access
    - _Requirements: 5.5_

- [x] 7. Implement Metrics Panel
  - [x] 7.1 Create Metrics Panel HTML structure and styling
    - Create grid layout for metric cards
    - Style cards with labels, values, and units
    - Apply color coding: green (good), amber (neutral), red (poor)
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5, 6.6_
  
  - [x] 7.2 Implement metric update functions
    - Write `updateMetric(name, value)` function
    - Write `updateFromSSE(event)` to process SSE result events
    - Write `formatValue(name, value)` for display formatting
    - Add smooth CSS transitions for value changes
    - _Requirements: 6.7, 11.4_

- [x] 8. Checkpoint - Ensure panels and controls work correctly
  - Ensure all tests pass, ask the user if questions arise.

- [x] 9. Implement Drawing Window component
  - [x] 9.1 Create Drawing Window HTML structure and styling
    - Create 280x280px canvas for drawing (10x MNIST resolution)
    - Add "Predict" and "Clear" buttons
    - Add result display area for prediction output
    - _Requirements: 7.1, 7.2, 7.6_
  
  - [x] 9.2 Implement drawing functionality
    - Write `handleMouseDown(x, y)` to start drawing stroke
    - Write `handleMouseMove(x, y)` to continue drawing stroke
    - Write `handleMouseUp()` to end drawing stroke
    - Use thick brush (20-25px) with quadratic curves for smoothing
    - _Requirements: 7.2_
  
  - [x] 9.3 Implement canvas-to-image conversion
    - Write `canvasToImage()` function to extract canvas data
    - Resize to 28x28 grayscale using bilinear interpolation
    - Invert colors (white background → black, black stroke → white)
    - Encode as base64 PNG for transmission
    - _Requirements: 7.4_
  
  - [x] 9.4 Implement prediction submission
    - Write `predict()` function to send image to backend
    - Call new `/predict_canvas` endpoint with base64 image
    - Display prediction result (digit and confidence)
    - Update Metrics Panel with prediction data
    - _Requirements: 7.3, 7.5, 7.7_

- [x] 10. Implement backend endpoints for new UI features
  - [x] 10.1 Add `/dashboard` route to serve dashboard.html
    - Create Flask route that renders `dashboard.html` template
    - Optionally update root route `/` to redirect to `/dashboard` or serve dashboard directly
    - _Requirements: 10.1_
  
  - [x] 10.2 Add `/predict_canvas` endpoint for drawing predictions
    - Accept POST requests with base64-encoded PNG image
    - Decode base64 and handle data URL prefix removal
    - Convert to 28x28 grayscale using PIL
    - Normalize pixel values and flatten to array
    - Run forward propagation through neural network
    - Return JSON with digit, confidence, and scores for all digits
    - Handle errors gracefully (invalid image format, decoding errors)
    - _Requirements: 7.3, 7.4, 7.5_
  
  - [x] 10.3 Add `/weights` endpoint for connection visualization
    - Accept GET requests with optional layer parameter
    - Return weight matrices for specified layer or all layers
    - Convert numpy arrays to JSON-serializable lists
    - Include biases in response
    - Handle invalid layer requests with error messages
    - Add error handling for edge cases (empty weights, invalid indices)
    - _Requirements: 4.1, 4.3, 4.4, 4.5_

- [x] 11. Implement Training Controller
  - [x] 11.1 Create training configuration dialog
    - Create modal dialog with duration slider (1-60 minutes)
    - Add learning rate input field (0.001-0.1)
    - Display batch size (fixed at 10, read-only)
    - Add "Start" and "Cancel" buttons
    - _Requirements: 8.2_
  
  - [x] 11.2 Implement training start/stop functionality
    - Write `startTraining(duration, lr)` to execute `/train` command
    - Change "Start Training" button to "Stop Training" when active
    - Show progress bar during training
    - Update Neural Visualizer in real-time during training
    - _Requirements: 8.1, 8.3, 8.4, 8.5, 8.6_

- [x] 12. Implement Session Manager
  - [x] 12.1 Implement session save functionality
    - Write `saveSession()` to trigger `/save` command
    - Receive session JSON from SSE result event
    - Write `downloadJSON(data, filename)` to trigger browser download
    - Generate filename with timestamp
    - _Requirements: 9.1, 9.2, 9.3_
  
  - [x] 12.2 Implement session load functionality
    - Add file input element for session file selection
    - Write `loadSession(file)` to read and parse JSON file
    - Write `validateSession(data)` to check architecture compatibility
    - POST session data to `/load_session` endpoint
    - Display success or error message
    - _Requirements: 9.4, 9.5, 9.6, 9.7_

- [x] 13. Checkpoint - Ensure all features work end-to-end
  - Ensure all tests pass, ask the user if questions arise.

- [x] 14. Implement animations and visual polish
  - [x] 14.1 Add smooth transitions for panel open/close
    - Apply CSS transitions to panel visibility and position
    - Animate Neural Visualizer resize when panels toggle
    - Add fade-in animations for log entries
    - _Requirements: 10.5_
  
  - [x] 14.2 Add neuron activation animations during training
    - Implement smooth color transitions for activation changes
    - Use `requestAnimationFrame` for 60 FPS rendering
    - Add subtle glow effect for highly activated neurons
    - _Requirements: 1.4, 8.5_
  
  - [x] 14.3 Add progress indicators and loading states
    - Show progress bar during training and testing
    - Add loading spinner for network requests
    - Display busy indicator in Toolbar status
    - _Requirements: 11.5_

- [x] 15. Implement accessibility features
  - [x] 15.1 Add keyboard navigation support
    - Implement tab order: Toolbar → Panels → Canvas
    - Add Enter/Space activation for buttons
    - Add Escape key to close modals and panels
    - Add arrow keys for neuron selection in canvas
    - _Requirements: 10.3_
  
  - [x] 15.2 Add ARIA labels and semantic HTML
    - Add ARIA labels to all interactive elements
    - Add ARIA live regions for log updates and metrics
    - Use semantic HTML structure (header, main, aside, nav)
    - Add alt text for visual elements
    - _Requirements: 10.3_
  
  - [x] 15.3 Ensure color contrast and focus indicators
    - Verify minimum 4.5:1 contrast ratio for text
    - Add visible focus indicators with 3:1 contrast
    - Test high contrast mode compatibility
    - Ensure large click targets (minimum 44x44px)
    - _Requirements: 10.6_

- [x] 16. Performance optimization
  - [x] 16.1 Optimize canvas rendering
    - Implement dirty rectangle tracking (only redraw changed regions)
    - Batch connection line rendering
    - Use off-screen canvas for complex rendering
    - Debounce `/snapshot` polling (max 10 requests/second)
    - _Requirements: 1.4, 1.5_
  
  - [x] 16.2 Optimize memory usage
    - Limit log history to 1000 entries
    - Clear old SSE event listeners on cleanup
    - Dispose of canvas contexts when panels close
    - _Requirements: 5.3_

- [x] 17. Final integration and testing
  - [x] 17.1 Test complete training workflow
    - Start training with various durations and learning rates
    - Verify real-time activation updates in Neural Visualizer
    - Verify metrics update correctly during training
    - Verify log entries appear in correct order
    - _Requirements: 8.1, 8.2, 8.5, 8.6, 11.1, 11.2, 11.4_
  
  - [x] 17.2 Test drawing and prediction workflow
    - Draw various digits on canvas
    - Verify prediction results are accurate
    - Verify metrics update with prediction data
    - Verify Neural Visualizer shows activation for drawn digit
    - _Requirements: 7.2, 7.3, 7.4, 7.5, 7.7_
  
  - [x] 17.3 Test session save/load workflow
    - Save session after training
    - Load session in new browser session
    - Verify weights and biases are restored correctly
    - Verify architecture compatibility validation works
    - _Requirements: 9.1, 9.2, 9.3, 9.5, 9.6, 9.7_
  
  - [x] 17.4 Test interactive features
    - Drag neurons and verify positions persist
    - Click neurons and verify detail modal appears
    - Assign custom names and verify they display correctly
    - Hover over neurons and verify tooltips appear
    - Click Neuron Arrays and verify expansion works
    - _Requirements: 2.4, 2.5, 2.6, 3.2, 3.3, 3.4, 3.5, 3.6_
  
  - [x] 17.5 Test panel toggle and layout
    - Open and close each panel (Log, Metrics, Drawing)
    - Verify Neural Visualizer resizes correctly
    - Verify multiple panels can be open simultaneously
    - Verify responsive layout on different screen sizes
    - _Requirements: 10.3, 10.4_

- [x] 18. Final checkpoint - Complete implementation
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- **Application Name**: kronos.io (reflected in page title, header, and branding)
- This implementation preserves the existing Flask backend and SSE streaming architecture
- Three new backend endpoints are required:
  - `/dashboard` - serves the new dashboard.html template
  - `/predict_canvas` - handles canvas-based digit predictions
  - `/weights` - provides weight data for connection visualization
- The existing `/snapshot`, `/command`, and `/load_session` endpoints remain unchanged
- All frontend code uses vanilla JavaScript (no framework dependencies)
- The implementation follows a progressive enhancement approach: core visualization first, then interactivity, then polish
- Each checkpoint ensures incremental validation before proceeding to the next phase
- Testing tasks are integrated into the workflow rather than separated
- The implementation uses Python for all backend endpoints as specified by the user
