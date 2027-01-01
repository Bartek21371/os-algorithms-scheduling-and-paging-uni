# FIFO second chance v1 algorithm for page replacement

from collections import deque

def run_fifo_second_chance_v1(pages, num_frames):
    # Handle number of frames lower or equal zero
    if num_frames <= 0:
        raise ValueError("Number of frames must be greater than zero")

    frames = deque()
    ref_bits = {}
    page_faults = 0

    for page in pages:
        # Check page hit
        if page in ref_bits:
            ref_bits[page] = 1
            continue
        page_faults += 1  # page not in memory

        # Handle page release when limit occur
        if len(frames) == num_frames:
            while True:
                oldest = frames.popleft()
                if ref_bits[oldest] == 1:
                    ref_bits[oldest] = 0
                    frames.append(oldest)
                else:
                    del ref_bits[oldest]
                    break
        frames.append(page)
        ref_bits[page] = 0
    return page_faults
