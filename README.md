# 📰 News Command Center | 新聞指揮中心

> One dashboard. Multiple perspectives. Smarter daily reading.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?logo=github&logoColor=white)
![Daily Update](https://img.shields.io/badge/Daily_Update-04%3A30_SGT-2EA44F)

News Command Center brings **15 news sources** together in one dashboard.
Scan the daily headlines, switch between English and Traditional Chinese,
and save stories to read later. Open a headline to visit the original publisher.

🌐 **[Launch News Command Center](https://loyukling.github.io/newspaper-command-center/)**

---

## 📖 Table of Contents

- [About the Project](#-about-the-project)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [News Sources](#-news-sources)
- [Daily Reading Routine](#-daily-reading-routine)
- [System Architecture](#-system-architecture)
- [Automation Schedule](#-automation-schedule)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Deployment](#-deployment)
- [Security and Privacy](#-security-and-privacy)
- [Known Limitations](#-known-limitations)
- [Future Improvements](#-future-improvements)
- [Learning Outcomes](#-learning-outcomes)
- [Contributing](#-contributing)
- [Disclaimer](#-disclaimer)
- [Author](#-author)
- [Acknowledgements](#-acknowledgements)

---

## 💡 About the Project

As a network engineer and cybersecurity postgraduate student,
staying informed about current affairs, emerging technologies,
financial markets and industry developments is essential to my
personal and professional growth.

However, visiting multiple news websites every morning can be
time-consuming, distracting and overwhelming.

I created News Command Center to simplify my daily reading routine,
reduce information overload and develop a more structured approach
to continuous learning.

The idea is simple.

**Open one website every morning and discover what is happening
around the world.**

This project also provides a practical opportunity to explore
Python automation, RSS integration, frontend development and
automated deployment using GitHub Actions.

---

## 🎯 Project Objectives

| Objective | Description |
|---|---|
| Save time | Reduce the need to visit multiple news websites |
| Automate repetitive tasks | Retrieve and organise headlines automatically |
| Expand knowledge | Explore topics beyond my professional specialisation |
| Encourage continuous learning | Establish a consistent daily reading habit |
| Improve accessibility | Support English and Chinese readers |
| Reduce information overload | Organise news into manageable sources |
| Develop technical skills | Apply automation and software engineering concepts |

---

## ✨ Key Features

### 📰 Centralised News Dashboard

Access headlines from multiple international, regional and
specialist news sources through a single interface.

### 🔄 Automated Daily Updates

GitHub Actions is scheduled to start the daily build at **4:30 AM Singapore time**.
The new edition appears after deployment finishes.

### 🌏 Bilingual Interface

Switch between English and Traditional Chinese according to
your reading preference.

- English
- 繁體中文

### 🔍 Search and Filtering

Use these controls in the daily edition.

- Keyword search
- Publisher selection
- Language filtering

### 🔖 Personal Bookmarks

Save interesting articles for later reading without creating
an account.

Bookmarks are stored locally in the browser.

### 🌐 Headline Translation

Translate headlines through Google Translate to improve
accessibility across languages.

### 📈 Financial Market Updates

Access financial market developments through an integrated
TradingView news widget.

### 🛡️ Cybersecurity Intelligence

Stay informed about cybersecurity threats, security advisories,
networking developments and industry updates.

### 📱 Responsive Design

Designed to support reading across desktop and mobile devices.

---

## 📚 News Sources

Choose **All sources** to browse the daily edition, live personal RSS updates from
CNA and CSA Singapore, and the official TradingView widget. Each source also has
its own tab. The daily build is scheduled for 04:30 SGT; the dashboard shows the
actual edition date and browser feed check status. Already-open visible tabs
check for newly published editions every minute without needing a page reload. Publishers may not post new
articles every day, and GitHub Actions schedules can be delayed.

| Source | What you’ll find | Updates |
|---|---|---|
| [BBC News](https://www.bbc.com/news/world) | World news and geopolitics | Daily |
| [聯合早報](https://www.zaobao.com.sg/) | Singapore, Greater China and [財經](https://www.zaobao.com.sg/finance) | Daily |
| [TIME](https://time.com/) | Politics, society and culture | Daily |
| [National Geographic](https://www.nationalgeographic.com/) | Science, nature and exploration | Daily |
| [The Hacker News](https://thehackernews.com/) | Cyber threats and vulnerabilities | Daily |
| [Cisco Blogs](https://blogs.cisco.com/) | [Networking](https://blogs.cisco.com/networking) and [security](https://blogs.cisco.com/security) | Daily |
| [MIT News · AI](https://news.mit.edu/topic/artificial-intelligence2) | AI research and applications | Daily |
| [TechCrunch · AI](https://techcrunch.com/category/artificial-intelligence/) | AI products, startups and industry news | Daily |
| [INSEAD Knowledge](https://knowledge.insead.edu/) | Leadership, management and strategy | Daily |
| [香港電台 RTHK](https://news.rthk.hk/rthk/ch/) | Hong Kong local and financial news | Daily |
| [中央社](https://www.cna.com.tw/) | International affairs and technology from Taiwan’s Central News Agency | Daily |
| [iThome](https://www.ithome.com.tw/) | Enterprise IT, infrastructure and cybersecurity | Daily |
| [CNA Singapore](https://www.channelnewsasia.com/) | Singapore, Asia and [business](https://www.channelnewsasia.com/business) | Live browser RSS (checked on open and every five minutes while visible) |
| [CSA Singapore](https://www.csa.gov.sg/) | Cybersecurity alerts and advisories | Live browser RSS (checked on open and every five minutes while visible) |
| [TradingView](https://www.tradingview.com/news/) | Financial markets and economic news | Embedded widget |

**Reading in Chinese?** Select the Chinese language filter in **All sources**
to see headlines from 聯合早報, 香港電台 RTHK, 中央社 and iThome.
Switching the interface language changes the controls. To translate an individual
headline, use its translation link.

---

## ☕ Daily Reading Routine

News Command Center is designed to support a structured
30-minute morning reading routine.

| Duration | Category | Reading Focus |
|---|---|---|
| 5 minutes | 🌍 Global Affairs | What is happening around the world? |
| 5 minutes | 🇸🇬 Singapore and Asia | What is happening closer to home? |
| 5 minutes | 📈 Financial Markets | What is happening in the economy? |
| 5 minutes | 🛡️ Cybersecurity and Networking | What should I know professionally? |
| 5 minutes | 🤖 Artificial Intelligence | What technologies are shaping the future? |
| 5 minutes | 💼 Leadership and Discovery | What can I learn outside my specialisation? |
| **30 minutes** | **Daily Total** | **Continuous learning** |

### Suggested Reading Strategy

1. Scan headlines to identify important developments.
2. Select three to five interesting articles.
3. Bookmark longer articles for later reading.
4. Explore at least one topic outside your professional field.
5. Reflect on one new idea or insight from the day.

---

## ⚙️ System Architecture

News Command Center uses a static website architecture with
automated data collection and deployment.

```mermaid
flowchart TD
    A[GitHub Actions] --> B[Python Build Script]
    C[RSS Feeds] --> B
    D[Publisher Websites] --> B

    B --> E[Extract and Parse Headlines]
    E --> F[Organise News Data]
    F --> G[Generate Static HTML]

    H[HTML Template] --> G
    G --> I[GitHub Pages]

    I --> J[News Command Center]

    K[CNA Singapore RSS] --> J
    L[CSA Singapore RSS] --> J
    M[TradingView Widget] --> J

    J <--> N[Browser Local Storage]
    J --> O[Original Publishers]
```

### Data Collection

The Python build script retrieves news headlines from
configured RSS feeds and publisher websites.

The build script handles the following tasks.

- Concurrent data retrieval
- RSS and XML parsing
- HTML content extraction
- Headline organisation
- Date processing
- Selected feed deduplication
- Error handling

### Website Generation

Collected headlines are converted into structured JSON data
and embedded into an HTML template.

The build process generates a static website that can be
deployed through GitHub Pages.

### Client-Side Functionality

JavaScript powers the interactive features.

- Keyword searching
- Language switching
- Publisher filtering
- Bookmark management
- External RSS retrieval
- Financial market widget integration

### Deployment

GitHub Actions publishes the generated website automatically
through GitHub Pages.

The main dashboard does not require a dedicated application
server or database.

---

## ⏰ Automation Schedule

The daily edition is generated automatically through
GitHub Actions.

| Configuration | Details |
|---|---|
| Update frequency | Daily |
| Singapore time | 4:30 AM SGT |
| Hong Kong time | 4:30 AM HKT |
| UTC time | 8:30 PM on the previous day |
| Deployment platform | GitHub Pages |
| Automation platform | GitHub Actions |
| Manual execution | Supported |
| Automatic deployment on push | Enabled |

### GitHub Actions Schedule

```yaml
on:
  push:
    branches: [main]

  schedule:
    - cron: '30 20 * * *'

  workflow_dispatch:
```

The scheduled workflow uses UTC.

Actual execution and publication times may vary depending
on GitHub Actions availability and the time required to
retrieve external news sources.

The [source table](#-news-sources) shows how each source updates.
If a daily feed fails, the build can still publish the remaining headlines.
If all daily feeds fail, the previous edition stays online.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data collection and website generation |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive dashboard functionality |
| RSS | News feed retrieval |
| XML | Structured feed parsing |
| JSON | Headline data representation |
| curl | HTTP data retrieval |
| GitHub Actions | Workflow automation and CI/CD |
| GitHub Pages | Static website hosting |
| Local Storage | Bookmark and language preferences |
| Google Translate | Headline translation |
| TradingView | Financial market news integration |

---

## 📂 Project Structure

```text
newspaper-command-center/
│
├── .github/
│   └── workflows/
│       └── daily.yml
│
├── build.py
├── template.html
├── wallpaper.webp
└── README.md
```

| File | Description |
|---|---|
| `daily.yml` | Scheduled automation and deployment workflow |
| `build.py` | Retrieves, processes and organises news headlines |
| `template.html` | Contains the dashboard design and interactive features |
| `wallpaper.webp` | Dashboard background image |
| `README.md` | Project documentation |

The build script generates the following output directory.

```text
public/
├── index.html
└── wallpaper.webp
```

The generated `public` directory is deployed to GitHub Pages.

---

## 🚀 Getting Started

### Option 1 — Use the Live Website

No installation or account registration is required.

1. Open [News Command Center](https://loyukling.github.io/newspaper-command-center/).
2. Select your preferred interface language.
3. Browse the daily headlines.
4. Select a publisher or search for a topic.
5. Bookmark interesting articles.
6. Open the original article to continue reading.

### Option 2 — Run Locally

#### Prerequisites

Ensure the following are available on your computer.

- Python 3.9 or later
- Git
- curl
- Internet connection
- Asia/Singapore time zone data

The build script uses Python's standard library.

#### Step 1 — Clone the repository

```bash
git clone https://github.com/loyukling/newspaper-command-center.git
```

#### Step 2 — Navigate to the project directory

```bash
cd newspaper-command-center
```

#### Step 3 — Generate the website

```bash
python3 build.py
```

#### Step 4 — Start a local web server

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

#### Step 5 — Open the dashboard

Visit the following URL in your browser.

[http://localhost:8000](http://localhost:8000)

### Windows Users

Depending on your Python installation, use the following
commands in PowerShell.

```powershell
py build.py
py -m http.server 8000 --bind 127.0.0.1 --directory public
```

If Python cannot locate the required time zone data, install
the `tzdata` package.

```powershell
py -m pip install tzdata
```

---

## ☁️ Deployment

The project is hosted using GitHub Pages and deployed
automatically through GitHub Actions.

### Deploy Your Own Version

1. Fork this repository.
2. Navigate to your repository settings.
3. Select **Pages**.
4. Set the deployment source to **GitHub Actions**.
5. Enable GitHub Actions workflows for your fork.
6. Navigate to the **Actions** tab.
7. Select **Daily edition**.
8. Click **Run workflow**.
9. Wait for the deployment to complete successfully.

### Deployment Workflow

```mermaid
flowchart TD
    A[Scheduled Trigger] --> D[GitHub Actions]
    B[Manual Trigger] --> D
    C[Push to Main] --> D
    D --> E[Run build.py]
    E --> F[Generate Public Directory]
    F --> G[Upload Pages Artifact]
    G --> H[Deploy to GitHub Pages]
```

### Useful Links

- [Live Website](https://loyukling.github.io/newspaper-command-center/)
- [GitHub Repository](https://github.com/loyukling/newspaper-command-center)
- [GitHub Actions](https://github.com/loyukling/newspaper-command-center/actions)
- [Deployment Workflow](.github/workflows/daily.yml)

---

## 🔐 Security and Privacy

News Command Center follows a lightweight design that minimises
the need to collect and store personal information.

### User Privacy

- No account registration is required.
- No personal profile is required.
- No dedicated user database is maintained.
- Bookmarks are stored locally in the browser.
- Language preferences are stored locally in the browser.

### Application Design

- Static website hosting
- No dedicated backend application server
- No API keys required for the current news collection process
- External links configured with browser isolation attributes
- Restricted GitHub Actions workflow permissions

### Third-Party Services

External publishers and services may receive information when
users access their content or when embedded services are loaded.

The dashboard connects to the following services.

- TradingView
- Google Translate
- CNA Singapore
- CSA Singapore
- External news publishers

Users should refer to the respective providers' privacy policies
for information about their data processing practices.

---

## ⚠️ Known Limitations

| Limitation | Description |
|---|---|
| External dependencies | News availability depends on third-party publishers |
| Subscription requirements | Some original articles may require paid access |
| Daily updates | Scheduled headlines may not reflect breaking news immediately |
| RSS availability | Publishers may modify or discontinue their feeds |
| Browser restrictions | Cross-origin restrictions may prevent certain feeds from loading |
| Local bookmarks | Saved articles are not synchronised across devices |
| Translation accuracy | Automated translations may contain inaccuracies |
| Website changes | Publisher redesigns may affect headline extraction |
| Workflow delays | Scheduled deployments may occasionally experience delays |
| Source diversity | The selected publishers do not represent every perspective |

News Command Center is intended as a starting point for daily
reading. Readers are encouraged to cross-reference important
information with multiple reputable sources.

---

## 🗺️ Future Improvements

The following features are being considered for future development.

### Phase 1 — User Experience

- [ ] Dark mode
- [ ] Customisable dashboard layout
- [ ] Estimated reading time
- [ ] Recently viewed articles
- [ ] Font size adjustment
- [ ] Improved mobile experience

### Phase 2 — Personalised Reading

- [ ] Customisable news sources
- [ ] Personal reading categories
- [ ] Daily reading progress tracker
- [ ] Reading history
- [ ] Bookmark export
- [ ] Reading streaks

### Phase 3 — AI and Automation

- [ ] AI-generated daily news summaries
- [ ] Automated topic classification
- [ ] Cross-publisher duplicate detection
- [ ] Personalised article recommendations
- [ ] Weekly news digest
- [ ] Automated keyword alerts

### Phase 4 — Knowledge Management

- [ ] Notion integration
- [ ] Personal knowledge archive
- [ ] Article annotations
- [ ] Monthly reading analytics
- [ ] Knowledge gap analysis
- [ ] Daily learning reflections

### Phase 5 — Reliability and Security

- [ ] Automated feed health checks
- [ ] Source availability monitoring
- [ ] Improved error reporting
- [ ] Automated testing
- [ ] Dependency and workflow security reviews
- [ ] Build performance monitoring

---

## 🎓 Learning Outcomes

This project was developed to strengthen both technical
capabilities and practical problem-solving skills.

| Area | Skills Developed |
|---|---|
| Python Programming | Data extraction, processing and automation |
| Web Development | HTML, CSS and JavaScript |
| Data Integration | RSS, XML and JSON processing |
| Automation | Scheduled workflows and repetitive task elimination |
| DevOps | Continuous integration and deployment |
| Cloud Hosting | Static website deployment through GitHub Pages |
| Cybersecurity | Privacy considerations and workflow permissions |
| System Design | Integration of multiple external data sources |
| Reliability | Error handling and external dependency management |
| User Experience | Responsive design and bilingual accessibility |

---

## 🤝 Contributing

Suggestions, feedback and improvements are welcome.

Contributions are welcome in these areas.

- Additional publicly accessible news feeds
- Accessibility improvements
- User interface enhancements
- Performance optimisation
- Bug fixes
- Documentation improvements

To propose an improvement, please open an issue describing
your suggestion or the problem you encountered.

[Report a Bug or Suggest a Feature](https://github.com/loyukling/newspaper-command-center/issues)

Please respect publisher terms of use, copyright requirements
and applicable content licensing restrictions.

---

## 📢 Disclaimer

News Command Center is an independent personal project created
for educational and informational purposes.

All news headlines, articles, trademarks and associated content
belong to their respective owners and publishers.

This project provides links to original sources and does not
bypass subscription requirements or paywalls.

News Command Center is not affiliated with, endorsed by or
sponsored by any of the listed news organisations.

Financial information displayed through this dashboard is
provided for general informational purposes and should not
be interpreted as financial or investment advice.

---

## 👩🏻‍💻 Author

### Krystal Lo

**Network Engineer | MSc Cyber Security Student**

Passionate about cybersecurity, network infrastructure,
cloud computing, automation and continuous learning.

My goal is to build practical technology solutions that
simplify everyday tasks, improve productivity and support
long-term personal and professional development.

- 🐙 [GitHub](https://github.com/loyukling)
- 🌐 [News Command Center](https://loyukling.github.io/newspaper-command-center/)

---

## 💙 Acknowledgements

Special thanks to the news publishers, technology providers
and open-source communities whose resources make this project
possible.

---

<div align="center">

### Stay curious. Stay informed. Keep learning.

Built with 💙 by Krystal Lo

**[Launch News Command Center](https://loyukling.github.io/newspaper-command-center/)**

⭐ If you find this project useful, consider giving it a star!

</div>
