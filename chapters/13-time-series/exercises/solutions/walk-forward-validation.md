# Solutions — walk-forward validation

1. The origins are 4, 6, 8 and 10; validation intervals are $[4,6),[6,8),[8,10),[10,12)$ with corresponding expanding training intervals $[0,o)$.
2. The rolling intervals are $[1,4),[3,6),[5,8)$.
3. Full-data means and scales depend on future observations, thereby giving the fitted preprocessing information that would not have been available at a real forecast origin. Fit the transform within each training window and apply it unchanged to that fold's validation data.

[Return to lesson](../../theory/walk-forward-validation.md)
