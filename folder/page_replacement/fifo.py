frames = int(input("Enter number of frames: "))
pages = list(map(int, input("Enter page reference string: ").split()))

frame_list = []
page_faults = 0
index = 0

for p in pages:
    if p not in frame_list:
        if len(frame_list) < frames:
            frame_list.append(p)
        else:
            frame_list[index] = p
            index = (index + 1) % frames
        page_faults += 1
    print(frame_list)

print("Total Page Faults:", page_faults)
