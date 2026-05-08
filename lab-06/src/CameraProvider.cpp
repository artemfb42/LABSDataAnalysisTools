#include "CameraProvider.hpp"
#include <iostream>

CameraProvider::CameraProvider() {
    cap.open(0);
    if (!cap.isOpened()) {
        std::cerr << "Error" << std::endl;
    }
}

CameraProvider::~CameraProvider() {
    cap.release();
}

bool CameraProvider::getFrame(cv::Mat& frame) {
    cap >> frame;
    return !frame.empty();
}