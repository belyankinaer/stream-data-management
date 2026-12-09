class FileReader:
    def __init__(self, filename):
        self.file = open(filename, "r", encoding="utf-8")

    def __iter__(self):
        return self

    def __next__(self):
        line = self.file.readline()

        if line == "":
            self.file.close()
            raise StopIteration

        return line.rstrip("\n")
