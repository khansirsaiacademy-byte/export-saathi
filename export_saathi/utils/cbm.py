"""CBM / carton calculation — Export Document (Module C).

CBM per carton = (L x W x H cm) / 1,000,000  (cubic metres)
Total CBM = per-carton CBM x no. of cartons.
Container guide (approx, booking se pehle forwarder se verify karo):
  20ft ~ 28 CBM, 40ft ~ 58 CBM, 40ft HC ~ 68 CBM.
"""
def carton_cbm(length_cm, width_cm, height_cm):
    return (float(length_cm) * float(width_cm) * float(height_cm)) / 1_000_000

def cartons_to_cbm(length_cm, width_cm, height_cm, no_of_cartons):
    return round(carton_cbm(length_cm, width_cm, height_cm) * int(no_of_cartons), 3)

def container_fit(total_cbm):
    if total_cbm <= 28: return "20ft (approx)"
    if total_cbm <= 58: return "40ft (approx)"
    return "40ft HC / multiple containers (approx)"
