import sys
REQUIRED_PYTOHN = "python3"

def main():
    system_major= sys.version_info.major
    if REQUIRED_PYTOHN == "python":
        required_major = 2
    elif REQUIRED_PYTOHN == 'python3':
        required_major = 3
    else:
        raise ValueError("unreconized python interpreter: {}".format(
            REQUIRED_PYTOHN
        ))
    if system_major != required_major:
        raise TypeError(
            "this project requires python {}. Found: python {}".format(
                required_major, sys.version)
        )
    else:
        print(">>> Development environment passes all tests")
if __name__ == '__main__':
    main()