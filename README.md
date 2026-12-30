# IMUN ’26

A responsive conference website for the International Academy – Amman Model United Nations. Explore 17 committees, read the three-day programme and browse delegate resources. Two committees have Arabic pages with right-to-left layouts.

[**Live preview**](https://aldabbas908.github.io/imun-website/) · [Committees](https://aldabbas908.github.io/imun-website/forums2.html) · [لجنة هيئة الأمم المتحدة للمرأة](https://aldabbas908.github.io/imun-website/commitee13.html) · [Schedule](https://aldabbas908.github.io/imun-website/schedule.html)

[![IMUN ’26 homepage with committee navigation and conference details](docs/homepage.png)](https://aldabbas908.github.io/imun-website/)

**Prototype.** The site shows a sample registration process. It does not accept applications or payments. The PDFs, team and sponsor details are placeholders, and the schedule and contact details are provisional.

## Preview locally

Open [index.html](index.html) in a browser, or serve the repository root with Python 3.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Visit [localhost:8000](http://localhost:8000/). On Windows, use `py` in place of `python3`. The site uses plain HTML and a [shared stylesheet](style.css). It needs no build step or JavaScript. Google Fonts supplies the typefaces when online.

## Where to make changes

| Content | Files |
| --- | --- |
| Homepage and navigation | [index.html](index.html) and the shared navigation and footer markup in all 26 pages |
| Committee directory and pages | [forums2.html](forums2.html) and `commitee1.html` through `commitee17.html` |
| People and sponsors | [team2.html](team2.html) and [sponsors.html](sponsors.html) |
| Conference resources | [guides.html](guides.html), [downloads2.html](downloads2.html) and [schedule.html](schedule.html) |
| Registration and contact | [register2.html](register2.html) and [contact.html](contact.html) |

Keep the existing `commitee` spelling in file paths to preserve published links. For Arabic content, follow the `lang="ar"` and `dir="rtl"` markup in [committee 13](commitee13.html).

<details>
<summary>Replacing sample material</summary>

Use the same filenames and capitalization when replacing assets.

- **Branding** — `public/imunlogo.jpeg` and `public/Images/genericheader.jpg`
- **Team** — `public/Images/Team/*.jpg`
- **Committee logos and briefs** — `public/Images/Committees/commitee{N}logo.png` and `public/Topics/commitee{N}topic{1|2}.pdf`
- **Sponsors** — `public/Images/Sponsors/sponsor{1-6}.png` (1 gold, 2–3 silver, 4–6 bronze)
- **Guides, schedule and rules** — `public/Guides/*.pdf` and `public/Downloads/*.pdf`

Before using this for an event, confirm the contact email, Instagram handle, venue, fees, deadlines and schedule. Add the approved form link and update the prototype notices only once the relevant material is ready.

</details>

## Check and publish

Run `python3 .github/check_site.py` from the repository root to check local links, images, downloads and page anchors. On a narrow screen, try opening the menu with the keyboard and navigating to an Arabic committee.

GitHub Pages publishes the root of `main` automatically. Keep unpublished documents and personal data out of the repository.
