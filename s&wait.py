import time
import random

def stop_and_wait():
    total_frames = 5
    current_frame = 0
    
    print("--- Starting Stop-and-Wait Protocol ---")
    while current_frame < total_frames:
        print(f"\n[Sender] Sending Frame {current_frame}...")
        time.sleep(1) # Simulate network delay
        
        # Simulate a 25% chance of frame/ACK loss
        if random.random() < 0.25:
            print("[Network] Frame or ACK lost!")
            print("[Sender] Timeout! Retransmitting...")
            continue # Loop re-runs, retransmitting the same frame
        
        print(f"[Receiver] Received Frame {current_frame}")
        print(f"[Receiver] Sending ACK {current_frame + 1}...")
        time.sleep(1)
        
        print(f"[Sender] Received ACK {current_frame + 1}. Moving to next frame.")
        current_frame += 1

    print("\n--- Transmission Complete ---")

stop_and_wait()