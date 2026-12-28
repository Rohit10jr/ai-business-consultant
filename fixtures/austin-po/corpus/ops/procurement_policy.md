# Meridian Municipal Utilities — goods procurement, how the ledger works

Internal note, maintained by Procurement Operations. Last revised FY26.

## What a PO line is

Every goods purchase lands in the purchasing export as one line: commodity code and
description, quantity, unit of measure, unit price, line total, the master agreement it
released against (if any), the delivery order / purchase order id, award date, and the
vendor of record. The export is the system of record for goods spend; services run on a
separate ledger except where a goods-coded order carries a service component.

## Coding conventions that trip people up

- **Commodity codes are NIGP-based and mixed-generation.** Older 5-digit class codes and
  newer 7-digit item codes coexist; related purchases do not necessarily share a prefix.
  Grouping is an analyst's choice and should be stated.
- **Quantity may legitimately be zero.** Lump-sum releases, progress payments, blanket
  orders and service components are entered with `quantity = 0` and no unit of measure;
  the line total still carries the dollars. Per-unit arithmetic over lines without
  checking quantity is a known source of bad numbers.
- **Specifications live in the extended description.** Ratings (kVA), dimensions, grades
  and per-unit contract prices for bulk commodities are frequently recorded in the
  free-text extended description rather than in structured columns.

## The ProCard program

Small-dollar and storefront purchasing runs on purchasing cards. Card activity is settled
monthly through **blanket delivery orders** with the storefront vendors; by system
constraint each monthly settlement line must carry *some* commodity code, and the code
used is a representative one for the card program, not for the goods actually bought.
Card settlements are identifiable by their contract names (the card program's name appears
in them).

## Master agreements

Repeat commodities run on multi-year master agreements with negotiated pricing; releases
reference the agreement id. Lines without an agreement id are spot buys. Agreement renewal
is the main lever procurement has on price; renewals are scheduled per agreement, not per
commodity.
