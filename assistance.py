import datetime
import requests


def llama(prompt):
    url = "http://localhost:11434/api/generate"
    data = {"model": "llama3", "prompt": prompt}

    try:
        response = requests.post(url, json=data, stream=True)
        output = ""

        for line in response.iter_lines():
            if line:
                part = line.decode("utf-8")
                if '"response":"' in part:
                    text = part.split('"response":"')[1].split('"')[0]
                    output += text

        return output
    except:
        return "Llama server not responding."


def run_command(text):

    import os
    import wikipedia
    import webbrowser
    import pywhatkit as kit

    # TIME
    if "time" in text:
        return f"The time is {datetime.datetime.now().strftime('%H:%M:%S')}."

    # DATE
    if "date" in text:
        return f"Today's date is {datetime.date.today()}."

    # CALCULATE
    if "calculate" in text:
        expr = text.replace("calculate", "")
        try:
            result = eval(expr)
            return f"The answer is {result}"
        except:
            return "Could not calculate."

    # OPEN APPS
    if "notepad" in text:
        os.system("notepad")
        return "Opening Notepad."

    if "calculator" in text:
        os.system("calc")
        return "Opening Calculator."

    if "chrome" in text:
        webbrowser.open("https://www.google.com")
        return "Opening Google Chrome."

    if "youtube" in text:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    if "vs code" in text or "code" in text:
        os.system("code")
        return "Opening VS Code."

    # MUSIC
    if "play" in text:
        song = text.replace("play", "")
        kit.playonyt(song)
        return f"Playing {song} on YouTube."

    # WIKIPEDIA
    if "who is" in text or "what is" in text:
        try:
            return wikipedia.summary(text, sentences=2)
        except:
            return "I couldn't find information on that."

    # SEARCH
    if "search" in text:
        query = text.replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for {query}"

    # WEATHER
    if "weather" in text:
        city = text.replace("weather", "").strip()
        webbrowser.open(f"https://www.google.com/search?q=weather+{city}")
        return f"Showing weather for {city}"

    return llama(text)
