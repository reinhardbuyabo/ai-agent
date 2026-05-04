from functions.get_file_content import get_file_content

def main():
    working_dir = "calculator"
    lorem_contents = get_file_content(working_dir, "lorem.txt")
    print(lorem_contents)
    main_contents = get_file_content("calculator", "main.py")
    print(main_contents)
    calc_contents = get_file_content("calculator", "pkg/calculator.py")
    print(calc_contents)
    cat_contents = get_file_content("calculator", "/bin/cat")
    print(cat_contents)
    does_not_exist = get_file_content("calculator", "pkg/does_not_exist.py")
    print(does_not_exist)


main()
