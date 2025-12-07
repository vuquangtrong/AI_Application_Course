# Delay reason classification using OpenAI

Run:

``` bash
python3 classify_delay_reason.py
```

Output:

``` txt
Log Entry: Driver reported heavy traffic on highway due to construction
Classified Delay Reason: Traffic

Log Entry: Package not accepted, customer unavailable at given time
Classified Delay Reason: Customer Issue

Log Entry: Vehicle engine failed during route, replacement dispatched
Classified Delay Reason: Vehicle Issue

Log Entry: Unexpected rainstorm delayed loading at warehouse
Classified Delay Reason: Weather

Log Entry: Sorting label missing, required manual barcode scan
Classified Delay Reason: Sorting/Labeling Error

Log Entry: Driver took a wrong turn and had to reroute
Classified Delay Reason: Human Error

Log Entry: No issue reported, arrived on time
Classified Delay Reason: No Issue

Log Entry: Address was incorrect, customer unreachable
Classified Delay Reason: Customer Issue

Log Entry: System glitch during check-in at loading dock
Classified Delay Reason: Technical System Failure

Log Entry: Road accident caused a long halt near delivery point
Classified Delay Reason: Traffic
```
