# Codingal project rebuilds

The dashboard currently has 47 Practice projects. Project work is grouped into small Java programs and Python project studios; the table maps each dashboard assignment to its implementation.

| # | Dashboard project | File |
| --- | --- | --- |
| 1 | Calculator | `main10.java` |
| 2 | Student Register | `main11.java` |
| 3 | Rotate A Number | `main12.java` |
| 4 | Fibonacci series | `main13.java` |
| 5 | Rating System | `main14.java` |
| 6 | Is A number Even or Odd | `main15.java` |
| 7 | Leap Year(APCS A) | `main16.java` |
| 8 | Flowchart | `daily_routine.drawio` |
| 9 | AI Toolbox Upgrade – Build an Enhanced Multi-Tool AI App (Part 2) | `ai_toolbox_part2.py` |
| 10 | Build Your Own Modular AI Toolbox with Groq and Hugging Face API | `ai_toolbox_part1.py` |
| 11 | Build a Safer AI Image Generator with Your Own Prompt Filter | `ai_image_generator.py` |
| 12 | Build & Personalize: Your Own AI Math Tutor | `prompt_lab.py` |
| 13 | Build Your Own AI Teaching Assistant with Memory | `prompt_lab.py` |
| 14 | Enhanced AI Teaching Assistant with Context Memory and Role-Based Responses | `prompt_lab.py` |
| 15 | Refining AI-Generated Essays and Enhancing Writing Skills | `prompt_lab.py` |
| 16 | AI Response Modification and Optimization | `prompt_lab.py` |
| 17 | Advanced Reinforcement Learning & Role-Based Prompt Enhancement | `prompt_lab.py` |
| 18 | Exploring AI Learning Styles: Zero-Shot, One-Shot & Few-Shot Mastery | `prompt_lab.py` |
| 19 | Prompt Lab: Tune Your Creativity & Control | `prompt_lab.py` |
| 20 | AI Prompt Refinement: From Vague to Contextual | `prompt_lab.py` |
| 21 | Real-Time Speech Translation Application with Multiple Languages | `offline_voice_translation.py` |
| 22 | Smart Command Pro: Upgrade Your Voice Assistant | `voice_projects.py` |
| 23 | AIEPCM6L4ACP — Voice Assistant (Offline) | `offline_voice_translation.py` |
| 24 | Voice Master+: Extend Your Talking AI | `voice_projects.py` |
| 25 | “Say & See” – Your Mini Speech-to-Text Studio | `voice_projects.py` |
| 26 | My Voice, My Words: Build Your Own Voice-to-Text Assistant | `voice_projects.py` |
| 27 | Poster Studio | `vision_lab.py` |
| 28 | Dance Class Judge | `vision_lab.py` |
| 29 | Robot Vacuum Depth Check | `vision_lab.py` |
| 30 | Sticker Shop | `vision_lab.py` |
| 31 | ID Card Cut-Out | `vision_lab.py` |
| 32 | Library Camera Guesses | `vision_lab.py` |
| 33 | Next Word Notebook | `text_projects.py` |
| 34 | Recipe Box Search | `text_projects.py` |
| 35 | Pet Shop Search | `text_projects.py` |
| 36 | Canteen Comment Box | `text_projects.py` |
| 37 | Bakery Help Desk Sorter | `text_projects.py` |
| 38 | Building a Gesture-Controlled Photo App with Real-Time Filters | `gesture_projects.py photo` |
| 39 | Gesture-Controlled Scrolling System Using Hand Gestures | `gesture_projects.py scroll` |
| 40 | Implementing Gesture-Based Volume and Brightness Control | `gesture_projects.py controls` |
| 41 | Implementing Gesture Control with OpenCV | `gesture_projects.py draw` |
| 42 | Enhancing Your Image Processing with Color Filters and Edge Detection | `live_vision.py` |
| 43 | Image Manipulation Challenge | `vision_lab.py` |
| 44 | Real-Time Face Detection and Emotion Detection | `face_emotion.py` |
| 45 | Real-Time Color Filter Application with Adjustable Parameters | `live_vision.py` |
| 46 | Enhancing Edge Detection and Filtering for Real-World Applications | `vision_lab.py` |
| 47 | Annotating Image Width | `vision_lab.py` |

“Test Your Learning” is a separate dashboard item already submitted at `../main9.java`.

## Setup

Install the core packages from `requirements.txt` and the matching optional list (`requirements_voice.txt`, `requirements_camera.txt`, or `requirements_emotion.txt`). Most browser apps launch from this folder with `streamlit run <file>.py`. The camera projects launch with `python gesture_projects.py draw`, `scroll`, `controls`, or `photo`; `python live_vision.py` opens the live image lab. Camera demos need a working webcam and a local graphical desktop.

The AI text and image apps need an `HF_TOKEN` environment variable or Streamlit secret with Inference Providers access. Speech recognition, translation, and generated speech use online services and need an internet connection. The safer image prompt check is a basic phrase filter, not a complete safety system.

Some classroom tasks describe pretrained depth, pose, segmentation, or emotion models. This rebuild implements the requested calculations and interactive demonstrations, but model-specific predictions need the corresponding model weights and hardware. The dance project accepts landmark coordinates; the depth exercise accepts a sample depth grid; sticker and ID card cut-outs use OpenCV GrabCut. Review those sample-based outputs and tailor the flowchart to your own routine before submitting.
