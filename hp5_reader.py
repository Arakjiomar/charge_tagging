#!/usr/bin/env python3
import h5py
import numpy as np

def inspect_h5(path, dataset_name="events"):
    with h5py.File(path, "r") as f:
        print("Top-level branches:")
        for key in f.keys():
            print(f"  - {key}")

        obj = f.get(dataset_name)
        if obj is None:
            print(f"\n'{dataset_name}' not found.")
            return

        if isinstance(obj, h5py.Dataset):
            print(f"\nDataset '{dataset_name}':")
            print("  shape:", obj.shape)
            print("  dtype:", obj.dtype)
            # For structured arrays, this lists column names without loading data
            if obj.dtype.names:
                print("  columns:", list(obj.dtype.names))
        else:
            print(f"\n'{dataset_name}' is a group. Contents:")
            for key in obj.keys():
                print(f"  - {key}")


def probe_branch(path, dataset_name="events", branch_name="Dmeson_mass", sample_size=10):
    with h5py.File(path, "r") as f:
        dset = f.get(dataset_name)
        if dset is None or not isinstance(dset, h5py.Dataset):
            print(f"\n'{dataset_name}' not found or not a dataset.")
            return

        if dset.dtype.names is None or branch_name not in dset.dtype.names:
            print(f"\nBranch '{branch_name}' not found in '{dataset_name}'.")
            return

        values = dset[branch_name][:]
        print(f"\nBranch '{branch_name}':")
        print("  shape:", values.shape)
        print("  dtype:", values.dtype)
        print("  min/max:", np.nanmin(values), np.nanmax(values))
        print(f"  first {sample_size}:", values[:sample_size])

if __name__ == "__main__":
    # Replace with your file path
    # inspect_h5("/global/cfs/cdirs/atlas/jmw464/gn3_data/charge_pub/mc23d_ttbar.h5")
    file_path = "/global/cfs/cdirs/atlas/wcharm/minintuples/v24.3.0/ttbar.h5"
    inspect_h5(file_path)
    probe_branch(file_path, branch_name="Dmeson_mass")

    
