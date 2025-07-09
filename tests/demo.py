from geometry import square, circle, area_stats

def main():
    square1 = square(4)
    circle1 = circle(4)
    print(f"The area of square with side length 4 is {square1.area()}")
    print(f"The area of circle with radius 4 is {circle1.area()}")
    stats = area_stats(square1, circle1)
    print ("\nSummary Statistics")
    for k, v in stats.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()