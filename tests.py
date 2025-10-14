from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

# print("Result for current directory:")
# print(get_files_info("calculator", "."))

# print("Result for current directory:")
# print(get_files_info("calculator", "pkg"))

# print("Result for current directory:")
# print(get_files_info("calculator", "/bin"))

# print("Result for current directory:")
# print(get_files_info("calculator", "../"))

# -------------------------------------- WRITING FILE ------------------------
    # print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    # print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))




def test():
    print(run_python_file("calculator", "main.py"))

    print("-------------BETWEEN RUNS -------------")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("-------------BETWEEN RUNS -------------")
    print(run_python_file("calculator", "tests.py"))

    print("-------------BETWEEN RUNS -------------")
    print(run_python_file("calculator", "../main.py"))

    print("-------------BETWEEN RUNS -------------")
    print(run_python_file("calculator", "nonexistent.py"))

    print("-------------BETWEEN RUNS -------------")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    test()


