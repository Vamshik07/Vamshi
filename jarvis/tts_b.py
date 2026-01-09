import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

Chrome_options = Options()

Chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
Chrome_options.add_experimental_option("useAutomationExtension", False)

Chrome_options.add_argument("--disable-blink-features=AutomationControlled")
Chrome_options.add_argument("--disable-infobars")
Chrome_options.add_argument("--log-level=3")
Chrome_options.add_argument("--autoplay-policy=no-user-gesture-required")
Chrome_options.add_argument("--mute-audio=false")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=Chrome_options)

driver.get("about:blank")

driver.execute_script("""
Object.defineProperty(navigator, 'webdriver', {
    get: () => undefined
});
""")

def speak(text):
    print(text)
    driver.execute_script("""
        var voices = speechSynthesis.getVoices();
        var femaleVoice = voices.find(v =>
            v.name.toLowerCase().includes("female") ||
            v.name.toLowerCase().includes("zira") ||
            v.name.toLowerCase().includes("susan")
        );
        var msg = new SpeechSynthesisUtterance(arguments[0]);
        msg.voice = femaleVoice || voices[1];
        msg.rate = 1;
        msg.pitch = 1.2;
        msg.volume = 2;
        speechSynthesis.speak(msg);
    """, text)
    time.sleep(3)

speak("Orey Saai ")
speak("Guddha Muskoni chepina pani chey")
