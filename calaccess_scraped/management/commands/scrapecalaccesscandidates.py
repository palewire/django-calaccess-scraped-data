"""Run all scraper commands."""

# Files
import csv
import pathlib
import re

from bs4 import BeautifulSoup

from calaccess_scraped import get_data_directory, get_html_directory

# Django
from calaccess_scraped.management.commands import CalAccessCommand


class Command(CalAccessCommand):
    """Scrape the candidate data."""

    help = "Scrape CAL-ACCESS data and sync it with the database"
    data_dir = get_data_directory()
    html_dir = get_html_directory()

    def handle(self, *args: object, **options: object) -> None:
        """Make it happen."""
        super().handle(*args, **options)

        html_list = list(pathlib.Path(self.html_dir).glob("candidates/*.html"))
        election_list = []
        candidate_list = []
        for html_path in html_list:
            print(html_path)
            with html_path.open() as f:
                html = f.read()
            soup = BeautifulSoup(html, "html.parser")

            election_id = int(html_path.name.replace(".html", ""))
            url = f"https://cal-access.sos.ca.gov/Campaign/Candidates/list.aspx?view=certified&electNav={election_id}"

            links = soup.find_all("a", href=re.compile(r"^.*electNav=\d+"))
            this_link = [
                link for link in links if f"electNav={election_id}" in link["href"]
            ][-1]

            name = this_link.find_next_sibling("span").text.strip()

            election_dict = {
                "url": url,
                "id": election_id,
                "name": name,
                "year": int(name[:4]),
            }
            election_list.append(election_dict)

            # Parse out the candidates
            for section in soup.find_all("a", {"name": re.compile(r"[a-z]+")}):
                # Check that this data matches the structure we expect.
                section_name_el = section.find("span", {"class": "hdr14"})

                # If it doesn't, skip this one
                if not section_name_el:
                    continue

                # Loop through all the rows in the section table
                for office in section.find_all("td"):
                    # Check that this data matches the structure we expect.
                    title_el = office.find("span", {"class": "hdr13"})

                    # If it doesn't, skip
                    if not title_el:
                        continue

                    # Pull the candidates out
                    for c in office.find_all("a", {"class": "sublink2"}):
                        candidate_dict = {
                            "office": title_el.text.strip(),
                            "election_id": election_id,
                            "id": self.get_group(re.match(r".+id=(\d+)", c["href"])),
                            "name": c.text.strip(),
                            "url": url,
                        }
                        candidate_list.append(candidate_dict)

                    for c in office.find_all("span", {"class": "txt7"}):
                        candidate_dict = {
                            "office": title_el.text.strip(),
                            "election_id": election_id,
                            "id": "",
                            "name": c.text.strip(),
                            "url": url,
                        }
                        candidate_list.append(candidate_dict)

        with (pathlib.Path(self.data_dir) / "CandidateElectionItem.csv").open("w") as f:
            writer = csv.DictWriter(f, fieldnames=["url", "id", "name", "year"])
            writer.writeheader()
            writer.writerows(
                sorted(election_list, key=lambda x: x["year"], reverse=True)
            )

        with (pathlib.Path(self.data_dir) / "CandidateItem.csv").open("w") as f:
            writer = csv.DictWriter(
                f, fieldnames=["url", "election_id", "id", "office", "name"]
            )
            writer.writeheader()
            writer.writerows(candidate_list)
