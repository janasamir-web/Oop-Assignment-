# Classes
class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = str(value).strip()

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if value <= 0:
            raise ValueError("DeliveryFee must be greater than 0.")
        self._delivery_fee = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if value is None or not str(value).strip():
            raise ValueError("Destination cannot be empty or whitespace.")
        self._destination = str(value).strip()

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        self.delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description  : {self.description}")
        print(f"Weight       : {self.weight} KG")
        print(f"Delivery Fee : {self.delivery_fee} EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)

    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value < 0:
            raise ValueError("ExtraFee must be greater than or equal to 0.")
        self._extra_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self):
        print("Express Shipment")
        super().print_shipment()
        print(f"Extra Fee    : {self.extra_fee} EGP")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination, delivery_address)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value is None or not str(value).strip():
            raise ValueError("DestinationCountry cannot be null, empty, or whitespace.")
        self._destination_country = str(value).strip()

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value < 0:
            raise ValueError("CustomsFee must be greater than or equal to 0.")
        self._customs_fee = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self):
        print("International Shipment")
        super().print_shipment()
        print(f"Destination Country: {self.destination_country}")
        print(f"Customs Fee        : {self.customs_fee} EGP")
        print(f"Estimated Cost     : {self.estimated_cost} EGP")


class DeliveryCenter:
    MAX_CAPACITY = 20

    def __init__(self, center_name):
        self.center_name = center_name
        self._shipments = [None] * self.MAX_CAPACITY
        self._count = 0

    def __getitem__(self, index):
        if not isinstance(index, int) or index < 0 or index >= self._count:
            raise IndexError("Shipment index out of range.")
        return self._shipments[index]

    def __setitem__(self, index, value):
        if not isinstance(index, int) or index < 0 or index >= self._count:
            raise IndexError("Shipment index out of range.")
        if not isinstance(value, Shipment):
            raise TypeError("Expected a Shipment object.")
        self._shipments[index] = value

    def add_shipment(self, shipment):
        if self._count >= self.MAX_CAPACITY:
            print("Delivery center is full.")
            return False
        self._shipments[self._count] = shipment
        self._count += 1
        print("Shipment Added Successfully.")
        return True

    def find_shipment(self, tracking_code):
        for i in range(self._count):
            if self._shipments[i].tracking_code == tracking_code:
                return self._shipments[i]
        return None

    def remove_shipment(self, tracking_code):
        for i in range(self._count):
            if self._shipments[i].tracking_code == tracking_code:
                for j in range(i, self._count - 1):
                    self._shipments[j] = self._shipments[j + 1]
                self._shipments[self._count - 1] = None
                self._count -= 1
                return True
        return False

    def print_all_shipments(self):
        print(f"Delivery Center {self.center_name}")
        if self._count == 0:
            print("No shipments available.")
            return
        for i in range(self._count):
            self._shipments[i].print_shipment()
            print()


# main
def __main__():
    center_name = input("Enter Delivery Center Name:\n").strip()
    center = DeliveryCenter(center_name)

    # 1. Standard Shipment
    print("\n--- Standard Shipment ---")
    s_code = input("Tracking Code: ").strip()
    s_desc = input("Description: ").strip()
    s_weight = float(input("Weight: "))
    s_fee = float(input("Delivery Fee: "))
    s_dest = input("Destination: ").strip()
    s_addr = input("Delivery Address: ").strip()
    standard = StandardShipment(s_code, s_desc, s_weight, s_fee, s_dest, s_addr)

    # 2. Express Shipment
    print("\n--- Express Shipment ---")
    e_code = input("Tracking Code: ").strip()
    e_desc = input("Description: ").strip()
    e_weight = float(input("Weight: "))
    e_fee = float(input("Delivery Fee: "))
    e_dest = input("Destination: ").strip()
    e_addr = input("Delivery Address: ").strip()
    e_extra = float(input("Extra Fee: "))
    express = ExpressShipment(e_code, e_desc, e_weight, e_fee, e_dest, e_addr, e_extra)

    # 3. International Shipment
    print("\n--- International Shipment ---")
    i_code = input("Tracking Code: ").strip()
    i_desc = input("Description: ").strip()
    i_weight = float(input("Weight: "))
    i_fee = float(input("Delivery Fee: "))
    i_dest = input("Destination: ").strip()
    i_addr = input("Delivery Address: ").strip()
    i_country = input("Destination Country: ").strip()
    i_customs = float(input("Customs Fee: "))
    international = InternationalShipment(i_code, i_desc, i_weight, i_fee, i_dest, i_addr, i_country, i_customs)

    # Add shipments
    print()
    center.add_shipment(standard)
    center.add_shipment(express)
    center.add_shipment(international)

    # Print all shipments
    print()
    center.print_all_shipments()

    # Search for a shipment
    search_code = input("Enter Tracking Code to Search: ").strip()
    found = center.find_shipment(search_code)
    if found:
        print("Shipment Found:")
        found.print_shipment()
    else:
        print("Shipment Not Found.")

    # Remove one shipment
    remove_code = input("\nEnter Tracking Code to Remove: ").strip()
    if center.remove_shipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment Not Found.")

    # Print remaining shipments
    print()
    center.print_all_shipments()


__main__()