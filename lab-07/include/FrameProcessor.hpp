#pragma once
#include <opencv2/opencv.hpp>
#include "KeyProcessor.hpp"
#include "FaceDetector.hpp"

class FrameProcessor {
public:
    int brightnessOffset = 50;
    cv::Point lastMouseClick = {-1, -1};
    void process(cv::Mat& frame, ProcessMode mode, FaceDetector& faceDetector);
    void setMouseClick(int x, int y);
};
