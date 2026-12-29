# KPI & Metric Contracts for Dashboards and Reports

Use this before any dashboard or report that shows business numbers. This file defines what a number means. Layout and charts belong to `../../maxilun-craft/references/bento-dashboard-recipes.md`; written reports to `../../maxilun-docsmith/references/business-reporting.md`.

---

## 1. One Contract per Metric

| Field | Example |
|---|---|
| Question answered | Are orders leaving on time? |
| Formula | orders shipped by promised date / orders promised in the period |
| Grain | one order |
| Included and excluded | cancelled orders excluded; split shipments count once, on the last parcel |
| Period and time zone | calendar month, Asia/Jakarta |
| Source and owner | `orders`, `shipments`; Head of Logistics |
| Freshness | hourly |
| Target | from the owner, with its date, or "not set" |

If the owner has not confirmed a formula, label the number provisional on the screen. Never invent a target, and never colour a value good or bad without one.

## 2. Calculation Errors to Prevent

- **Fan-out**: joining orders to order lines and summing the order total counts it once per line. Aggregate to the grain first, then join.
- **Average of averages**: compute a total ratio from summed numerators and denominators.
- **Distinct counts** do not add up across days or branches.
- **Stock against flow**: headcount on a date and hires in a month need different aggregation.
- **Partial periods**: compare month-to-date with the same number of days, not with a full month.
- **Null against zero**: no data is not zero. A zero denominator shows as not available.
- Keep actual, target, forecast, and cumulative values visibly separate.

## 3. Meanings That Differ by Division

| Area | Settle first |
|---|---|
| Finance | cash or accrual; gross or net; posted only; currency and rate date |
| Sales | booked, invoiced, or recognized; lead or opportunity |
| Marketing | attribution window; paid or organic; duplicates across channels |
| HR | snapshot or flow; hide small groups that identify a person |
| Purchasing | date of order, receipt, or invoice |
| Warehouse | on hand, reserved, or available; unit conversion |
| Production | planned time, shift boundary, reject and rework; OEE needs all three of its parts defined |
| Quality | defects or defective units; sample or population |
| Maintenance | what counts as a failure; planned or unplanned downtime |
| Customer service | working hours or clock hours; reopened tickets |
| IT operations | maintenance windows; percentile rather than mean latency |
| Education | academic year and semester; active or registered students; data cut-off date |
| Public budget | ceiling, commitment, or realization; original or revised budget |

Build only the divisions requested, with working data. A menu of empty modules is not a dashboard.

## 4. Access & Freshness

- Enforce row access in the query or the database (`multi-tenant-isolation-rls.md`). Hiding a widget protects nothing.
- Export, drilldown, and scheduled email obey the same filters and rights as the screen.
- Show when data was last updated, and mark it stale once it passes the freshness target.
- Mark sample data as sample data.
- Approving a payment or controlling a device from a dashboard is a separate feature with its own authorization.

## 5. Proof

Reconcile each metric with the source system for one closed period, and record both figures. Test an empty period, a zero denominator, a filter that crosses a month boundary, and a user with restricted access. Check query time on realistic volume.
