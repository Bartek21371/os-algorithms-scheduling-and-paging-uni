# MFU (Most Frequently Used) algorithm for page replacement

def run_mfu(pages, num_frames):
    # Handle number of frames lower or equal zero
    if num_frames <= 0:
        raise ValueError("Number of frames must be greater than zero")

    frames = {}
    page_faults = 0

    for page in pages:
        # Check page hit
        if page in frames:
            frames[page] += 1
            continue
        page_faults += 1

        # Handle page release when limit occur
        if len(frames) == num_frames:
            victim = max(frames, key=frames.get)  # func max looking for keys in earliest time order and resolve tie-breaking (select earliest page from dict)
            del frames[victim]

        # Load new page with counter set to 1 (loaded is included as use)
        frames[page] = 1
    return page_faults
