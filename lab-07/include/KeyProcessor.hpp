#pragma once

enum class ProcessMode { NORMAL, INVERT, BLUR, CANNY, FACE };

class KeyProcessor {
public:
    ProcessMode currentMode = ProcessMode::NORMAL;
    bool processKey(int key);
};
