from extract import extract_all
from transform import transform_all
from load import load_all


def main() -> None:


    extract_all()
    transform_all()
    load_all()



if __name__ == "__main__":
    main()