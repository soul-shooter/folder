frames = int(input("Enter number of frames: "))
pages = list(map(int, input("Enter page reference string: ").split()))

frame_list = []
page_faults = 0
recent = {}

for i, p in enumerate(pages):
    if p not in frame_list:
        if len(frame_list) < frames:
            frame_list.append(p)
        else:
            lru = min(recent, key=recent.get)
            idx = frame_list.index(lru)
            frame_list[idx] = p
        page_faults += 1
    recent[p] = i
    print(frame_list)

print("Total Page Faults:", page_faults)
