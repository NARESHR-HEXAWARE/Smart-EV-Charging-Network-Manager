class EVError(Exception): pass
class OverlapError(EVError): pass
class CompatibilityError(EVError): pass
class MaintenanceError(EVError): pass
class InsufficientWalletError(EVError): pass
class NotFoundError(EVError): pass
class ValidationError(EVError): pass
class LifecycleError(EVError): pass
