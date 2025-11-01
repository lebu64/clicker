#!/usr/bin/env python
# Example: python3 clicker.py --template proceed_while_running.png --interval 5 --confidence 0.999 --click-type left
import pyautogui
import cv2
import numpy as np
import time
import argparse
from datetime import datetime

class AdvancedScreenMonitor:
    def __init__(self, template_path, confidence=0.8, region=None):
        self.template_path = template_path
        self.confidence = confidence
        self.region = region  # (x, y, width, height) for specific screen region
        self.template = cv2.imread(template_path, cv2.IMREAD_COLOR)
        
        if self.template is None:
            raise ValueError(f"Template image {template_path} could not be loaded")
    
    def take_screenshot(self):
        """Take a screenshot (full screen or region)"""
        if self.region:
            screenshot = pyautogui.screenshot(region=self.region)
        else:
            screenshot = pyautogui.screenshot()
        
        return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    
    def find_template(self, screenshot):
        """Search for template using different methods"""
        methods = [cv2.TM_CCOEFF_NORMED, cv2.TM_CCORR_NORMED]
        
        for method in methods:
            result = cv2.matchTemplate(screenshot, self.template, method)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            
            if method in [cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED]:
                location = min_loc
                confidence = 1 - min_val
            else:
                location = max_loc
                confidence = max_val
            
            if confidence >= self.confidence:
                h, w = self.template.shape[:2]
                center_x = location[0] + w // 2
                center_y = location[1] + h // 2
                
                if self.region:
                    center_x += self.region[0]
                    center_y += self.region[1]
                
                return (center_x, center_y), confidence
        
        return None, max_val
    
    def click_at_position(self, position, click_type='left'):
        """Perform mouse action"""
        x, y = position
        
        # Smooth movement to position
        pyautogui.moveTo(x, y, duration=0.3)
        time.sleep(1.0)
        
        # Execute click
        if click_type == 'left':
            pyautogui.click()
        elif click_type == 'right':
            pyautogui.rightClick()
        elif click_type == 'double':
            pyautogui.doubleClick()
        
        print(f"{datetime.now().strftime('%H:%M:%S')} - {click_type}-click at {position}")

def main():
    parser = argparse.ArgumentParser(description='Screen monitoring and automation')
    parser.add_argument('--template', required=True, help='Path to template image')
    parser.add_argument('--interval', type=float, default=5, help='Monitoring interval in seconds')
    parser.add_argument('--confidence', type=float, default=0.8, help='Detection confidence threshold')
    parser.add_argument('--region', nargs=4, type=int, help='Screen region: x y width height')
    parser.add_argument('--click-type', choices=['left', 'right', 'double'], default='left', help='Mouse click type')
    
    args = parser.parse_args()
    
    try:
        monitor = AdvancedScreenMonitor(
            args.template, 
            args.confidence, 
            args.region
        )
        
        print(f"Monitoring started at {datetime.now().strftime('%H:%M:%S')}")
        print(f"Template: {args.template}")
        print(f"Interval: {args.interval}s")
        print(f"Confidence: {args.confidence}")
        print("Press Ctrl+C to stop...")
        
        while True:
            screenshot = monitor.take_screenshot()
            position, confidence = monitor.find_template(screenshot)
            
            if position:
                print(f"{datetime.now().strftime('%H:%M:%S')} - Template found (Confidence: {confidence:.3f})")
                monitor.click_at_position(position, args.click_type)
                
                # Short pause after successful action
                time.sleep(1)
            else:
                if confidence > 0.5:  # Only output if somewhat close
                    print(f"{datetime.now().strftime('%H:%M:%S')} - Not found (Best: {confidence:.3f})")
            
            time.sleep(args.interval)
            
    except KeyboardInterrupt:
        print(f"\nMonitoring stopped at {datetime.now().strftime('%H:%M:%S')}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
