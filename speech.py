import speech_recognition as sr
def recognize_speech_from_microphone():
    recognizer=sr.Recognizer()
    mic=sr.Microphone()

    while True:
        try:
            with mic as source:
                print("please speak something...")
                audio =recognizer.listen(source)
                print("Recognizing...")
                text=recognizer.recognize_google(audio)
                print(f"You said:{text}")
                # return text
                if text.lower()=="exit":
                    print("Exiting the program.")
                    break
        except sr.UnknownValueError:
            print("Sorry, i didn't understand. Please Try again.")
        except sr.RequestError as e:
            print(f"Could not request;{e}")
        except Exception as e:
            print(f"An error ocuured: {e}")
recognize_speech_from_microphone()