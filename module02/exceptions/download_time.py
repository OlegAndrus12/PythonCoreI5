"""How long will a download take?

time (s) = size (MB) * 8 / speed (Mbit/s)
Files are measured in megaBYTES, internet speed in megaBITS: 1 byte = 8 bits.

"abc" as input -> ValueError, speed 0 -> ZeroDivisionError,
Ctrl+C while typing -> KeyboardInterrupt (the user changed their mind).
"""

import time

#time.sleep()

BAR_WIDTH = 30
STEPS = 20
DEMO_SECONDS = 2  # the fake download is squeezed into 2 s, whatever the real time is


try:
    # Only the lines that can fail go here.
    size_mb = float(input("File size, MB: "))
    speed_mbps = float(input("Internet speed, Mbit/s: "))
    seconds = size_mb * 8 / speed_mbps
except ValueError:
    print("Invalid input: please enter a number, e.g. 700 or 12.5.")
except ZeroDivisionError:
    print("Speed is 0: no connection, the download will never finish.")
except KeyboardInterrupt:
    # Not a child of Exception, so "except Exception" would not catch it.
    print("\nCancelled.")
else:
    # Runs only if nothing failed: seconds is guaranteed to exist here.
    print(f"Download time: {seconds:.1f} s ({seconds / 60:.1f} min)")
    for step in range(STEPS):
        done = step / STEPS
        filled = int(BAR_WIDTH * done)
        progres_bar = "█" * filled + "░" * (BAR_WIDTH - filled)
        left = seconds * (1 - done)
        print(f"\r[{progres_bar}] {done:4.0%}  {size_mb * done:.0f}/{size_mb:.0f} MB  {left:.0f} s left ", end="", flush=True)
        time.sleep(DEMO_SECONDS)


#\r, \n, esc, enter, \t, \b
finally:
    # Runs always: after success, after any except, even after Ctrl+C.
    print("Download calculator closed.")