#include "FrameProcessor.hpp"

void FrameProcessor::setMouseClick(int x, int y) {
    lastMouseClick = cv::Point(x, y);
}

void FrameProcessor::process(cv::Mat& frame, ProcessMode mode, FaceDetector& faceDetector) {
    frame.convertTo(frame, -1, 1, brightnessOffset - 50);

    faceDetector.setFrame(frame);

    switch (mode) {
        case ProcessMode::INVERT:
            cv::bitwise_not(frame, frame);
            cv::putText(frame, "Mode: INVERT", cv::Point(10, 30), cv::FONT_HERSHEY_SIMPLEX, 1, cv::Scalar(0, 255, 0), 2);
            break;
        case ProcessMode::BLUR:
            cv::GaussianBlur(frame, frame, cv::Size(15, 15), 0);
            cv::putText(frame, "Mode: BLUR", cv::Point(10, 30), cv::FONT_HERSHEY_SIMPLEX, 1, cv::Scalar(0, 255, 0), 2);
            break;
        case ProcessMode::CANNY:
            cv::cvtColor(frame, frame, cv::COLOR_BGR2GRAY);
            cv::Canny(frame, frame, 50, 150);
            cv::cvtColor(frame, frame, cv::COLOR_GRAY2BGR);
            cv::putText(frame, "Mode: CANNY", cv::Point(10, 30), cv::FONT_HERSHEY_SIMPLEX, 1, cv::Scalar(0, 255, 0), 2);
            break;
        case ProcessMode::FACE:
            cv::putText(frame, "Mode: FACE (CLEAN)", cv::Point(10, 30), cv::FONT_HERSHEY_SIMPLEX, 1, cv::Scalar(0, 255, 0), 2);
            break;
        case ProcessMode::NORMAL:
        default:
            cv::putText(frame, "Mode: NORMAL", cv::Point(10, 30), cv::FONT_HERSHEY_SIMPLEX, 1, cv::Scalar(0, 255, 0), 2);
            break;
    }

    std::vector<cv::Rect> faces = faceDetector.getDetections();
    for (const auto& face : faces) {
        cv::rectangle(frame, face, cv::Scalar(0, 255, 0), 2);
    }

    if (lastMouseClick.x != -1) {
        cv::circle(frame, lastMouseClick, 20, cv::Scalar(0, 0, 255), -1);
    }
}
