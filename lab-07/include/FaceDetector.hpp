#pragma once
#include <opencv2/opencv.hpp>
#include <opencv2/dnn.hpp>
#include <thread>
#include <mutex>
#include <atomic>
#include <vector>

class FaceDetector {
private:
    cv::dnn::Net net;
    std::thread workerThread;
    std::mutex dataMutex;
    std::atomic<bool> isRunning;
    cv::Mat currentFrame;
    std::vector<cv::Rect> lastDetections;
    bool hasNewFrame = false;
    void detectLoop();

public:
    FaceDetector();
    ~FaceDetector();
    void setFrame(const cv::Mat& frame);
    std::vector<cv::Rect> getDetections();
};
