import os

LINE = "Kiddo I forgot my glasses when I hit reply on this family group thread from three weeks ago but I found my teeth and the pie is warm."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = LINE + "\n"
    if not (1 <= len(content) <= 200) or content.count("\n") != 1:
        raise ValueError("Invalid content length or newline count")
    with open(path, "w") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w") as f:
                f.write(content)
    except Exception:
        pass
    print(f"Successfully wrote '{LINE}' to {path}.")


if __name__ == "__main__":
    main()
