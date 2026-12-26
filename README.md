# Motor insurance claims with Python

Which drivers, places and cars claim most often, and which cost an insurer the most? This project answers that using 677,991 real French motor policies, with pandas and a standard insurance claims model.

![Claims by driver age](docs/images/claims_by_age.png)

## What I found

1. **Age matters most of the factors tested.** Drivers aged 18 to 20 claim 23.9 times per 100 years insured, about three times the average of 7.4.
2. **Built-up areas claim more.** The rate rises from 5.4 in rural areas to about 9.5 in the most built-up ones.
3. **Region matters, but less than it first seems.** Île-de-France claims 36% more often than Centre. After allowing for area, driver and car, that falls to about 9%.
4. **The car matters less.** Cars over 15 years old claim least, and diesel cars claim slightly more than petrol.
5. **A few claims drive the cost.** Only 0.3% of claims are over €50,000, but they make up 30% of the total cost.

| Driver age | Claims per 100 years insured | Average claim | Cost per year insured |
| --- | ---: | ---: | ---: |
| 18-20 | 23.9 | €2,562 | €612 |
| 21-25 | 13.1 | €1,799 | €235 |
| 26-30 | 8.2 | €1,753 | €143 |
| 31-40 | 6.9 | €1,748 | €121 |
| 41-50 | 7.6 | €1,664 | €126 |
| 51-60 | 6.9 | €1,727 | €119 |
| 61-70 | 6.2 | €1,651 | €102 |
| 71-80 | 5.9 | €2,105 | €125 |
| Over 80 | 6.1 | €1,730 | €106 |

*Costs count each claim up to €50,000, so one huge claim does not decide a group's result.*

## Do the results hold up?

The findings on area, region, car and age were checked with a **Poisson regression**, the standard model for claim counts. It separates each effect from the others, for example whether young drivers claim more only because of where they live.

The model was built on 80% of policies and tested on the other 20%. It expected 5,322 claims and there were 5,329. Policies it rated riskiest claimed 3.1 times as often as those it rated safest.

![Predicted and actual claims](docs/images/model_check.png)

## Run it yourself

You need Python 3.10 or later. On Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

On macOS or Linux, use `source .venv/bin/activate` for the second line.

Open the `notebooks` folder and run the four notebooks in order. The first one downloads the data (about 9 MB), so no account is needed. To run the tests, use `pytest`.

| Notebook | What it does |
| --- | --- |
| [01 Get the data](notebooks/01_get_data.ipynb) | Downloads both tables and checks they agree |
| [02 Check and prepare](notebooks/02_check_and_prepare.ipynb) | Finds misleading values and decides how to treat them |
| [03 Compare the groups](notebooks/03_compare_groups.ipynb) | Claim rate and cost by age, region, area and car |
| [04 Separate the effects](notebooks/04_separate_the_effects.ipynb) | Builds the model and tests it on unseen policies |

The results are saved in the notebooks, so you can read them on GitHub without running anything.

## What this cannot tell you

- **Which customers are profitable.** The data has no premiums.
- **What causes claims.** Miles driven, for example, is not recorded.
- **What happens in the UK today.** This is one French insurer, from about 2011 to 2013.
- **Which car brands are riskier.** The brand names were replaced with codes.
- **The exact cost of every claim.** Some are fixed amounts agreed between French insurers.

## Data and licence

The data is `freMTPL2freq` and `freMTPL2sev` from the R package [CASdatasets](https://github.com/dutangc/CASdatasets) by Christophe Dutang and Arthur Charpentier, published under the GPL (version 2 or later). It is downloaded, not stored here. It has no names or addresses, only policy numbers.

The code is under the [MIT License](LICENSE).
