from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from exception import *
def text(value):
    if not isinstance(value,str) or not value.strip(): raise ValidationError('Text cannot be empty')
    return value.strip()
def number(value, positive=False, places=2):
    try:
        n=Decimal(str(value))
        if not n.is_finite() or n<0 or (positive and n==0): raise ValueError()
        n=n.quantize(Decimal(1).scaleb(-places),rounding=ROUND_HALF_UP)
        if positive and n==0: raise ValueError()
        return n
    except (InvalidOperation,ValueError): raise ValidationError('Invalid nonnegative decimal')
def slot(start,end):
    if end<=start: raise ValidationError('End must follow start')
def reservation_rules(overlap,compatible,status):
    if overlap: raise OverlapError('Reservation overlaps another booking')
    if not compatible: raise CompatibilityError('Vehicle connector is incompatible')
    if status=='Maintenance': raise MaintenanceError('Charger is under maintenance')
def invoice(energy,tariff,wallet):
    amount=(number(energy,places=3)*number(tariff,True)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    if amount>wallet: raise InsufficientWalletError('Insufficient wallet balance')
    return amount
def transition(current,target):
    if target not in {'Requested':{'Confirmed','Cancelled'},'Confirmed':{'Completed','Cancelled'}}.get(current,set()): raise LifecycleError('Invalid reservation state change')
    return target
