def validate_dataset(data):

    required_fields = [
        "vehicle_capacity",
        "warehouse",
        "parcels",
        "roads"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    capacity = data["vehicle_capacity"]

    if type(capacity) is not int or capacity <= 0:
        raise ValueError(
            "Vehicle capacity must be a positive integer."
        )

    locations = set()

    for u, v, distance in data["roads"]:

        if distance <= 0:
            raise ValueError(
                "Road distance must be positive."
            )

        locations.add(u)
        locations.add(v)

    if data["warehouse"] not in locations:
        raise ValueError(
            "Warehouse not found in road network."
        )

    parcel_ids = set()

    for parcel in data["parcels"]:

        for field in [
            "id", "destination", "weight",
            "priority", "deadline"
        ]:
            if field not in parcel:
                raise ValueError(
                    f"Missing parcel field: {field}"
                )

        pid = parcel["id"]

        if pid in parcel_ids:
            raise ValueError(f"Duplicate parcel ID: {pid}")

        parcel_ids.add(pid)

        if type(parcel["weight"]) is not int or parcel["weight"] <= 0:
            raise ValueError(f"Invalid weight for {pid}")

        if parcel["priority"] <= 0:
            raise ValueError(f"Invalid priority for {pid}")

        if parcel["deadline"] <= 0:
            raise ValueError(f"Invalid deadline for {pid}")

        if parcel["destination"] not in locations:
            raise ValueError(f"Invalid destination for {pid}")

    return True