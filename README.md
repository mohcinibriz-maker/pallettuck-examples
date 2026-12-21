# How many pallets do 180 cartons need?

**[Open the free 3D pallet calculator](https://pallettuck.vercel.app/?utm_source=github&utm_medium=example&utm_campaign=free_launch#plan=in,16,12,11,18,180,48,40,6,45,60,1800,1)** and choose **Try this size** to compare the two layouts. No account required.

An order of 180 cartons needs five pallets in the first layout. A carton just 0.2 inches shorter lets a fifth layer fit on paper. The trade-off is easy to miss. That layer uses **every inch** of available height.

| Carton (in) | Cartons per layer (TI) | Layers (HI) | Capacity | Pallets | Last pallet | Headroom on a full pallet |
|---|---:|---:|---:|---:|---:|---:|
| 16 × 12 × 11 | 10 | 4 | 40 | 5 | 20 | 10 in |
| 16 × 12 × 10.8 | 10 | 5 | 50 | 4 | 30 | 0 in |

The 48 × 40 in pallet is 6 in tall and weighs 45 lb. Maximum loaded height is 60 in, maximum gross weight is 1,800 lb and each upright carton weighs 18 lb. Rotation on the deck is allowed.

**Try a real constraint.** Change the loaded height limit to 59 in. The shorter carton now fits only four layers. Check actual tolerances, padding, compression, stability, pallet ratings and carrier limits before using either layout.

<a href="https://pallettuck.vercel.app/?utm_source=github&amp;utm_medium=example&amp;utm_campaign=free_launch"><img src="example.png" alt="Four layers at 11 inches versus five layers at 10.8 inches. Click to try this example." width="440"></a>

## Compare your own options in a browser

1. Download [carton-options.csv](carton-options.csv) and open the [batch planner](https://pallettuck.vercel.app/?utm_source=github&utm_medium=example&utm_campaign=free_launch#batch).
2. Use inches and pounds with the default pallet above. Upload the file. Each row models a separate version of the same order. Compare the rows individually.
3. Substitute your dimensions and quantities, or use the [mixed pallet planner](https://pallettuck.vercel.app/?utm_source=github&utm_medium=example&utm_campaign=free_launch#mixed) for different products on one pallet. Keep customer details out of shared files.

## Run the example from Python

Download both files to one folder. With Python 3.8 or newer, run `python3 compare.py`. The script uses the standard library and sends the numeric inputs in each row to the free public [PalletTuck API](https://pallettuck.vercel.app/?utm_source=github&utm_medium=example&utm_campaign=free_launch#api). No API key is required. Use sample data for this exercise. The browser batch planner processes CSV files on your device.

[API specification](https://pallettuck.vercel.app/openapi.json) · [How TI and HI work](https://pallettuck.vercel.app/ti-hi-guide.html) · [Packing cost example](https://pallettuck.vercel.app/pallet-example.html)

This example is published by PalletTuck. If you find a difference between the calculator and a real packing pattern, open an issue with mock dimensions, your constraints and the result you expected. Please omit identifying information.
