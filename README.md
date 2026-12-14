# Python AI & Machine Learning Course

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-vision-5C3EE8?logo=opencv&logoColor=white)
![Speech](https://img.shields.io/badge/speech-pyttsx3%20%7C%20SpeechRecognition-1d5fe0)
![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey)

The code of my "AI with Python" course for school and university students: from making the computer talk to training real machine-learning models.

| # | Lesson | Files |
|---|---|---|
| 01 | Text to speech | `say_hello.py`, `speak_function.py` |
| 02 | Camera | `webcam.py` |
| 03 | Face detection (Haar cascades) | `face_detection.py`, `face_and_eyes.py`, `face_detection_v2.py` |
| 04 | Speech recognition | `listen_and_repeat.py`, `google_speech.py`, `voice_commands.py`, `voice_assistant.py` |
| 05 | Final project | `face_and_voice_assistant.py` (greets the person it sees), `health_assistant_bmi.py` |
| 06 | Machine learning basics | `numpy_basics.py`, `knn_real_vs_fake.py`, `knn_plot.py`, `linear_regression.py`, `decision_tree_music.py` |
| 07 | Image classification | `cats_vs_dogs_knn.py` with sample images |
| 08 | Movie recommender | `movie_recommender.py`: fills missing ratings, recommends similar movies |

## Setup

```bash
pip install numpy pandas matplotlib scikit-learn scikit-image opencv-python pyttsx3 SpeechRecognition pyaudio
```

Lessons 02–05 need a webcam or a microphone. Face detection uses the models that ship with OpenCV (`cv2.data.haarcascades`), so no extra files are needed.

## Checked

Every file compiles with Python 3. Lessons 06–08 were run end to end on sample data (for example, the cats vs. dogs classifier and the movie recommender run without errors).

## License

[CC BY-NC-SA 4.0](LICENSE): free to learn from and share with credit; **no commercial use** without permission.

---
Amirhossein Alizadeh · [amirhosseinalzd.github.io](https://amirhosseinalzd.github.io) · info@partiot.ir
