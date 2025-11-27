frames = int(input("Enter number of frames: "))
pages = list(map(int, input("Enter page reference string: ").split()))

frame_list = []
page_faults = 0

for i, p in enumerate(pages):
    if p not in frame_list:
        if len(frame_list) < frames:
            frame_list.append(p)
        else:
            future_uses = []
            for f in frame_list:
                if f in pages[i+1:]:
                    future_uses.append(pages[i+1:].index(f))
                else:
                    future_uses.append(float('inf'))
            idx = future_uses.index(max(future_uses))
            frame_list[idx] = p
        page_faults += 1
    print(frame_list)

print("Total Page Faults:", page_faults)
