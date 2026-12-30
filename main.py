import requests
from bs4 import BeautifulSoup


def decode_secret_message(url: str):
    """
    Fetches a published Google Doc at the given URL, parses a table of
    (x-coordinate, character, y-coordinate) entries, builds a 2D character
    grid from those entries, and prints it. Empty positions are filled with
    spaces so the printed output forms a readable graphic of uppercase letters.
    """
    # 1. Fetch the published Google Doc as HTML
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    # 2. Parse every table row; each data row has three <td> cells:
    #    x-coordinate | character | y-coordinate
    grid_data = []
    for row in soup.find_all("tr"):
        cells = row.find_all("td")
        if len(cells) == 3:
            try:
                x = int(cells[0].get_text(strip=True))
                char = cells[1].get_text(strip=True)
                y = int(cells[2].get_text(strip=True))
                grid_data.append((char, x, y))
            except ValueError:
                continue  # skip header row or any non-numeric cell

    if not grid_data:
        print("No grid data found in the document.")
        return

    # 3. Determine grid size and build it filled with spaces
    max_x = max(x for _, x, _ in grid_data)
    max_y = max(y for _, _, y in grid_data)
    grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]

    # 4. Place each character: y=0 is the top row, x=0 is the left column
    for char, x, y in grid_data:
        grid[y][x] = char

    # 5. Print every row joined into a single string
    for row in grid:
        print("".join(row))


# --- Run it ---
decode_secret_message(
    "https://docs.google.com/document/d/e/"
    "2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
)