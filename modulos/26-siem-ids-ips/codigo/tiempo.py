"""Clasificación explícita por tiempo de evento y recepción."""
from eventos import utc
def classify(event,received,window,allowed_late):
    if window<=0 or allowed_late<0: raise ValueError("window")
    ts=utc(event).timestamp(); arrival=utc(received).timestamp()
    bucket=int(ts//window)*window
    return {"bucket":bucket,"lag":arrival-ts,"state":"CLOCK_REVIEW" if arrival<ts else "LATE" if arrival>=bucket+window+allowed_late else "IN_WINDOW"}
