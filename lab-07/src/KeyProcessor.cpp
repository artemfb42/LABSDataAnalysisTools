#include "KeyProcessor.hpp"

bool KeyProcessor::processKey(int key) {
    key = key & 0xFF;
    
    if (key == 27) return false;

    if (key == '1') currentMode = ProcessMode::NORMAL;
    if (key == '2') currentMode = ProcessMode::INVERT;
    if (key == '3') currentMode = ProcessMode::BLUR;
    if (key == '4') currentMode = ProcessMode::CANNY;
    if (key == 'f' || key == 'F') currentMode = ProcessMode::FACE;

    return true;
}
