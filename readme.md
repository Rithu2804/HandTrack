AI-Powered Hand Gesture Mouse Controller

Project Overview

The AI-Powered Hand Gesture Mouse Controller is a Python-based computer vision application that enables users to control their computer mouse through real-time hand movements and gestures.

The system uses a webcam to capture hand movements, MediaPipe to detect and track hand landmarks, and PyAutoGUI to translate those movements into mouse actions.

Users can move the mouse cursor by moving their palm and perform a mouse click using a pinch gesture, bringing the thumb and index finger together.

Features

Real-Time Hand Tracking: Detects and tracks hand landmarks using MediaPipe.

Cursor Movement: Controls mouse cursor movement based on palm position.

Gesture-Based Clicking: Recognizes the pinch gesture between the thumb and index finger to perform mouse clicks.

Dead Zone Mechanism: Minimizes unnecessary cursor movements caused by minor hand movements.

Webcam Integration: Captures and processes live video using OpenCV.

Touch-Free Interaction: Provides an alternative method of interacting with a computer without a physical mouse.

Technologies Used

Technology      Application

Python          Core programming language

OpenCV          Webcam access and image processing

MediaPipe       Hand landmark detection and tracking

PyAutoGUI       Mouse movement and click automation

Math            Distance calculation and coordinate processing

How It Works

The application operates through the following steps:

Video Capture: OpenCV captures real-time video frames from the webcam.

Hand Detection: MediaPipe identifies the hand and detects its 21 landmarks.

Palm Position Calculation: Selected palm landmarks are used to calculate the center of the palm.

Cursor Mapping: The calculated palm coordinates are mapped to the screen dimensions.

Gesture Recognition: The distance between the thumb tip and index finger tip is calculated using the Euclidean distance formula.

Mouse Interaction: When the distance falls below a predefined threshold, PyAutoGUI performs a mouse click.

Gesture Controls

Hand Movement/Gesture           Mouse Action

Move palm                       Move mouse cursor

Pinch thumb and index finger    Perform mouse click

Press Q                         Exit the application

Installation and Setup

Prerequisites

Python

Webcam

Visual Studio Code or any Python-supported IDE

1. Clone the Repository

git clone https://github.com/Rithu2804/HandTrack.git

2. Navigate to the Project Directory

cd Hand-Gesture-Mouse-Controller

3. Create a Virtual Environment

python -m venv handenv

Activate the environment on Windows:

handenv\Scripts\activate

4. Install Dependencies

pip install -r requirements.txt

5. Run the Application

python main.py

Ensure that your webcam is connected and accessible before running the application.

Applications

Touch-free computer interaction

Human-Computer Interaction (HCI)

Gesture-based control systems

Accessibility-oriented interaction systems

Computer vision experimentation

Author  -  Rithanya K
