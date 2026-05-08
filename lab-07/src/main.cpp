#include <opencv2/opencv.hpp>
#include "CameraProvider.hpp"
#include "KeyProcessor.hpp"
#include "FrameProcessor.hpp"
#include "Display.hpp"
#include "FaceDetector.hpp"

FrameProcessor processor;

void onMouse(int event, int x, int y, int flags, void* userdata) {
    if (event == cv::EVENT_LBUTTONDOWN) {
        processor.setMouseClick(x, y);
    }
}

void onTrackbar(int val, void* userdata) {
    processor.brightnessOffset = val;
}

int main() {
    CameraProvider camera;
    KeyProcessor keyProc;
    FaceDetector faceDetector;
    Display display("Lab 7 - OpenCV Multithreading");

    cv::setMouseCallback(display.getWindowName(), onMouse, nullptr);

    int initBrightness = 50;
    cv::createTrackbar("Brightness", display.getWindowName(), &initBrightness, 100, onTrackbar);

    cv::Mat frame;

    while (true) {
        if (!camera.getFrame(frame)) {
            break;
        }

        processor.process(frame, keyProc.currentMode, faceDetector);
        display.show(frame);

        int key = cv::waitKey(30);
        if (!keyProc.processKey(key)) {
            break;
        }
    }

    return 0;
}
