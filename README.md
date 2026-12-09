# Why do patients miss GP appointments?

**A Tableau Public case study using NHS England's open *Appointments in General Practice* data for England, October 2025 – September 2026.**

🔗 **[Interactive dashboard on Tableau Public](https://public.tableau.com/views/WhydopatientsmissGPappointments/Overview)**
📄 **[Decision and cleaning log](gp-dna-cleaning-decision-log.xlsx)**

![Overview dashboard](01_overview.png)

---

## TL;DR

Of 365.1 million GP-practice appointments with a known outcome, **4.6% were missed** (DNA, "did not attend"). That is 16.7 million appointments in a year.

1. **Appointments booked more than 28 days ahead were missed 5.1× as often as same-day bookings** (9.1% vs 1.8%).
2. **The pattern held in every appointment mode.** It was steepest for face-to-face appointments (2.6% → 9.8%), so mode alone does not explain it.
3. **Nine ICBs hold 34% of appointments but 41% of missed appointments.**

**Scenario:** if appointments booked 28+ days ahead were missed at the 2–7 day rate (6.1%), about **590,000 more appointments a year** would be attended. At £30 each, that is roughly **£17.7m**.

---

## Brief

NHS England (2019) estimated that about 15.4 million GP appointments a year are missed without notice, at a cost of around £216m.

I wrote this case study for a **fictional stakeholder**: a primary care operations lead at an Integrated Care Board (ICB).

> *Where, and under what conditions, are GP-practice appointments most likely to be missed? Where should we target reminders or booking-policy changes to recover the most appointments?*

---

## Data and approach

- **Source:** NHS England, *Appointments in General Practice*: 12 monthly sub-ICB CSVs (~3.9m rows; 389.9m appointments). Each row is a count of appointments, so there are no patient-level records.
- **Tool:** Tableau Public. It has no Prep, so I unioned the files with a wildcard and did the cleaning in calculated fields.
- **Metric:** `DNA rate = SUM(DNA) / SUM(Attended + DNA)`.
  - Excluded: appointments with Unknown status (24.7m, 6.3%) and Unknown lead time (<0.1%).
  - Sensitivity check: counting every Unknown-status appointment as attended did not change the ICB ranking.
  - Rates are always calculated from summed counts, never by averaging percentages.
- **Validation:** my September 2026 total (34,134,084) matches NHS England's published figure of 34.1m.
- **Documentation:** every cleaning step and analysis decision is in the decision log, with the reason and its impact.

---

## Findings

### 1. The further ahead an appointment is booked, the more likely it is to be missed
DNA rate rises at every step of booking lead time: from **1.8% for same-day bookings to 9.1% for bookings made more than 28 days ahead**. That is a gap of 7.3 percentage points.

*Psychology angle:* the gradient is consistent with **prospective memory** failure, since a longer wait gives more time to forget. It is also consistent with **reduced perceived need**, since symptoms may ease while the patient waits. This is an association only, not proof of either explanation.

### 2. The lead-time pattern holds within every appointment mode
![Where to act dashboard](02_where_to_act.png)

| Mode | Booked 0–1 days ahead | Booked 28+ days ahead | Gap |
|---|---|---|---|
| Face-to-face | 2.6% | 9.8% | +7.2 pp (3.8×) |
| Home visit | 2.1% | 5.6% | +3.5 pp (2.7×) |
| Telephone | 2.4% | 4.4% | +2.0 pp (1.8×) |

Looked at on their own, face-to-face appointments are missed more often than telephone appointments (6.0% vs 3.0%). But telephone appointments are much more often booked at short notice: 62% are booked 0–1 days ahead, compared with 42% of face-to-face appointments. Splitting by mode and lead time together shows that the lead-time pattern remains within every mode. It also held when I split by staff type (GPs and other practice staff).

The gradient is steepest for face-to-face appointments, which take the most effort to attend. That is consistent with **access barriers**.

### 3. Nine ICBs account for 41% of missed appointments
Nine ICBs have both a DNA rate above England's and above-median appointment volume. Together they hold 34% of appointments but **41.4% of missed appointments** (6.9m of 16.7m).

### 4. October is a repeating spike
The monthly rate peaked at **5.5% in October 2025** and then stayed between 4.4% and 4.7%. To check whether October 2025 was a one-off, I went back to the raw files ([`october_check.py`](october_check.py)): **October 2024 shows the same spike (5.5%)**. In both years, the share of appointments booked more than 28 days ahead roughly doubled in October (9.1% in 2024 and 9.5% in 2025, compared with about 5% in other months).

Part of the spike therefore reflects a change in the mix of bookings. One plausible reason is autumn vaccination clinics booked weeks in advance, but I have not tested that. The rate for appointments booked less than 28 days ahead also rose in October (5.0% vs about 4.3% in other months), so the change in mix does not explain all of it.

### Other patterns
Appointments with other practice staff were missed more often than GP appointments (5.8% vs 3.3%). This may reflect **perceived importance**, or simply that the two groups see different types of appointment.

---

## Recommendations

1. **Target reminders at bookings made more than 28 days ahead.** These are 5% of appointments but 11% of missed appointments. The scenario above estimates about **590,000 appointments a year (≈£17.7m)** could be recovered. Sending reminders close to the appointment date fits the prospective-memory explanation, but this data cannot test whether such reminders work.
2. **Start with the nine priority ICBs.** A booking-policy review there would reach 41% of missed appointments.
3. **Plan for October.** Expect more long-lead bookings and a higher DNA rate, and time reminder campaigns to match.
4. **Improve how final appointment status is recorded.** 6.3% of appointments have an Unknown status. Video/online appointments booked at short notice show an implausibly low 0.3% DNA rate.

---

## Limitations

- **The data is aggregated.** It shows *when* and *where* missed appointments are more common, not *who* misses them or *why*. There is no information on age, deprivation or patient history.
- **These are associations, not causes.** Long-lead slots may be different kinds of appointment, such as reviews or vaccinations.
- **The scenario is an illustration, not a forecast.** It assumes 28+ day bookings could reach the 2–7 day rate. It ignores the cost of any intervention, and freed slots may not be reused. The £30 per appointment comes from NHS England's 2019 estimate and can be adjusted on the dashboard.
- **Coverage.** The data excludes Primary Care Network appointments and includes Covid-19 vaccinations. ICB boundaries changed in April 2026 (36 ICBs).

---

## Next steps

- Link to the Index of Multiple Deprivation (IMD) by area.
- Rebuild the core aggregation in SQL and connect Tableau to the output.
- Break October down by mode and staff type to test the vaccination-clinic explanation.

---

## Files

| File | What it is |
|---|---|
| `why-patients-miss-gp-appointments.twbx` | Tableau workbook (open in Tableau Public; includes the data extract) |
| `gp-dna-cleaning-decision-log.xlsx` | Decision and cleaning log |
| `october_check.py` | October 2024 vs 2025 check |
| `01_overview.png`, `02_where_to_act.png` | Final dashboard screenshots |
| `qa_*.png`, `filter_test_*.png`, `draft_*.png` | QA, filter-test and draft screenshots |

**Raw data is not in this repo** (12 monthly CSVs, ~1.3 GB). To reproduce, download the sub-ICB location CSVs for October 2025 – September 2026 from NHS England's [Appointments in General Practice](https://nhsd-proxy.openprescribing.net/data-and-information/publications/statistical/appointments-in-general-practice/appointments-in-general-practice-supporting-information) publication.

**Sources:** NHS England Digital, *Appointments in General Practice* and supporting information · NHS England (2019), *Missed GP appointments costing NHS millions* · Pulse, *Data lowdown: the DNA of DNAs*

*Tools: Tableau Public, Excel, Python (October check only). Author: Lee Wan (Coco).*
