# Codingal project rebuilds

Files in this folder cover the pending Practice assignments shown on the dashboard. The Java activities are separate files because the course asks for small individual programs. The daily routine diagram is generic; edit its steps to match your real routine before submitting.

| Project | File |
| --- | --- |
| Can you access Me! | `../main9.java` |
| Calculator | `main10.java` |
| Student Register | `main11.java` |
| Rotate A Number | `main12.java` |
| Fibonacci series | `main13.java` |
| Rating System | `main14.java` |
| Is A number Even or Odd | `main15.java` |
| Leap Year(APCS A) | `main16.java` |
| Flowchart | `daily_routine.drawio` |
| AI Toolbox Upgrade – Build an Enhanced Multi-Tool AI App (Part 2) | `ai_toolbox_part2.py` |

The movie-rating assignment only gave a short dashboard description, so the program asks for star ratings and computes their average. The number-rotation program moves the last digit to the front. The AI app needs a Hugging Face token named `HF_TOKEN`; the token is read from the environment or Streamlit secrets and is not stored in this repository.

To run the Python app, install `requirements.txt`, set `HF_TOKEN`, then run `streamlit run ai_toolbox_part2.py` from this folder. The Hugging Face request uses the Chat Completions endpoint documented by Hugging Face. The app keeps interaction history in Streamlit session state and has a basic example prompt filter; that filter is only a classroom demo.
