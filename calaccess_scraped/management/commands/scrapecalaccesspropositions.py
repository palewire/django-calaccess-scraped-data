"""Run all scraper commands."""

# Files
import csv
import pathlib
import re
import time

from bs4 import BeautifulSoup
from selenium import webdriver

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

        html_list = list(pathlib.Path(self.html_dir).glob("propositions/*.html"))
        election_list = []
        prop_list = []
        for html_path in html_list:
            with html_path.open() as f:
                html = f.read()

            soup = BeautifulSoup(html, "html.parser")

            election_id = int(html_path.name.replace(".html", ""))
            url = f"https://cal-access.sos.ca.gov/Campaign/Measures/list.aspx?session={election_id}"
            table_list = soup.find_all("table", id=re.compile("^ListElections1__"))
            # Parse out all the elections
            for table in table_list:
                election_dict = {
                    "name": table.caption.span.text,
                    "url": url,
                    "year": election_id,
                }
                election_list.append(election_dict)
                prop_urls = table.find_all("a")
                for a in prop_urls:
                    prop_dict = {
                        "url": "http://cal-access.sos.ca.gov/Campaign/Measures/"
                        + a["href"],
                        "election_name": election_dict["name"],
                        "id": self.get_group(re.match(r".+id=(\d+)", a["href"])),
                        "name": a.text,
                    }
                    prop_list.append(prop_dict)

        with (pathlib.Path(self.data_dir) / "PropositionElectionItem.csv").open(
            "w"
        ) as f:
            writer = csv.DictWriter(f, fieldnames=["name", "url", "year"])
            writer.writeheader()
            writer.writerows(
                sorted(election_list, key=lambda x: x["year"], reverse=True)
            )

        with (pathlib.Path(self.data_dir) / "PropositionItem.csv").open("w") as f:
            writer = csv.DictWriter(
                f, fieldnames=["url", "election_name", "id", "name"]
            )
            writer.writeheader()
            writer.writerows(prop_list)

        committee_list = []
        for prop in prop_list:
            html_path = (
                pathlib.Path(self.html_dir)
                / "proposition_committees"
                / f"{prop['id']}.html"
            )
            if html_path.exists():
                print(f"Opening {html_path}")
            else:
                print(f"Downloading {prop['url']}")
                firefox_options = webdriver.FirefoxOptions()
                firefox_options.add_argument("--headless")
                browser = webdriver.Firefox(options=firefox_options)
                browser.get(prop["url"])
                with html_path.open("w") as f:
                    f.write(browser.page_source)
                browser.close()
                time.sleep(1)

            with html_path.open() as f:
                html = f.read()

            prop_soup = BeautifulSoup(html, "html.parser")
            for table in prop_soup.find_all("table", cellpadding="4"):
                for row in table.find_all("tr")[1:]:
                    cell_list = row.find_all("td")
                    committee_dict = {
                        "election_name": prop["election_name"],
                        "proposition_id": prop["id"],
                        "proposition_name": prop["name"],
                        "id": cell_list[0].text,
                        "name": cell_list[1].text,
                        "position": cell_list[2].text,
                        "url": "http://cal-access.sos.ca.gov" + cell_list[1].a["href"],
                    }
                    committee_list.append(committee_dict)

        with (pathlib.Path(self.data_dir) / "PropositionCommitteeItem.csv").open(
            "w"
        ) as f:
            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "election_name",
                    "proposition_id",
                    "proposition_name",
                    "id",
                    "name",
                    "position",
                    "url",
                ],
            )
            writer.writeheader()
            writer.writerows(committee_list)
