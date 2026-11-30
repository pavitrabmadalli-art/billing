import sys

def calculate_total(shoes, clothes, smartphone, smartwatch, speaker):
    return shoes + clothes + smartphone + smartwatch + speaker

if __name__ == "__main__":
    shoes = float(sys.argv[1])
    clothes = float(sys.argv[2])
    smartphone = float(sys.argv[3])
    smartwatch = float(sys.argv[4])
    speaker = float(sys.argv[5])

    print("Total Purchase Amount:", calculate_total(
        shoes, clothes, smartphone, smartwatch, speaker))