from datetime import datetime
import os
#
def take_screenshot(driver, name="Screenshot"):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    folder = "screenshots"
    os.makedirs(folder, exist_ok=True)  # Agar folder nahi hai to create karega
    path = os.path.join(folder, f"{name}_{timestamp}.png")
    driver.save_screenshot(path)
    return path



