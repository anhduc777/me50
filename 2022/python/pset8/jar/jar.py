# Cookie Jar
# Manage a cookie jar with put and get operations

class CookieJar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.cookies = 0

    def __str__(self):
        return f"CookieJar(size={self.cookies})"

    def put(self, n):
        if n < 0:
            raise ValueError("Can't put negative number of cookies")
        if self.cookies + n > self.capacity:
            raise OverflowError("Cookie jar is full")
        self.cookies += n

    def take(self, n):
        if n < 0:
            raise ValueError("Can't take negative number of cookies")
        if n > self.cookies:
            raise ValueError("Not enough cookies in the jar")
        self.cookies -= n


def main():
    jar = CookieJar()
    jar.put(6)
    print(jar)
    jar.take(2)
    print(jar)


if __name__ == "__main__":
    main()
