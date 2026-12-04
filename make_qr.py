from pathlib import Path
import qrcode

def get_input(prompt):
    """Repeat the supplied prompt until input is not empty or whitespace-only.

    Return a string with surrounding whitespace removed, preserving spaces
    and punctuation within the response.
    """
    output = input(prompt)
    while not output:
        output = input(prompt)
    return output.strip(" ")


def png_filename(filename):
    """Return the filename as a string, appending .png only if needed.

    Keep an existing .png extension in any letter case: lab becomes lab.png,
    but lab.PNG stays lab.PNG. Do not prompt for input.
    """
    if filename[-4:].lower() != ".png":
        return filename + ".png"
    return filename


def save_qr(content, filename):
    """Use qrcode to encode the exact content and save a PNG in output/.

    The filename includes its extension, with no folder path. The helper
    code creates output/ beside this script. Save the image to output_path.
     Return nothing (None).
    """
    output_folder = Path(__file__).resolve().parent / "output"
    output_folder.mkdir(exist_ok=True)
    output_path = output_folder / filename

    # TODO: Create the QR code and save it to output_path.
    QR_code = qrcode.make(content)
    QR_code.save(output_path)
    print("Saved")


def main() -> None:
    """Use get_input to ask for a URL or message, then an output filename.

    Use png_filename to finalize the filename and save_qr to save the image.
    After saving, print "Saved " followed by the final filename.
    Return nothing (None).
    """
    content = get_input("input something: ")
    filename = png_filename(get_input("enter a filename: "))
    save_qr(content,filename)

if __name__ == "__main__":
    main()
