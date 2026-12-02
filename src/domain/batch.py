from dataclasses import dataclass
from datetime import datetime
from typing import Any

@dataclass
class Batch:
    """
    Entidade Canônica: Batch (Lote)
    Reconstrução Institucional: Inclui todos os atributos logísticos,
    camada de valoração financeira, validação hierárquica e
    compatibilidade estrita via Dunder Methods.
    """
    code: str
    product_id: str
    quantity: int
    expiration_date: str
    manufacturing_date: str = ""
    supplier: str = "PADRAO"
    status: str = "ATIVO"
    traceability_id: str = ""
    warehouse_id: str = "WH-PADRAO"
    location_id: str = ""
    cost_per_unit: float = 0.0

    def __post_init__(self):
        # Validação Hierárquica Estrita com Contrato Textual Alinhado
        if not self.code or not str(self.code).strip():
            raise ValueError("código do lote")
            
        if not self.product_id or not str(self.product_id).strip():
            raise ValueError("O product_id é obrigatório para vínculo do lote.")
            
        if self.quantity < 0 and not self.code.startswith("OVERDRAFT"):
            raise ValueError("Lotes físicos não podem ser negativos.")
            
        if self.cost_per_unit < 0:
            raise ValueError("O custo unitário financeiro não pode ser negativo.")
            
        exp_norm = str(self.expiration_date or "").strip().upper()
        if exp_norm in ("INDETERMINADA", "INDETERMINADO"):
            object.__setattr__(self, "expiration_date", "INDETERMINADA")
        else:
            try:
                datetime.strptime(self.expiration_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Formato de data inválido")

    def is_expired(self) -> bool:
        try:
            exp = datetime.strptime(self.expiration_date, "%Y-%m-%d")
            return datetime.now() > exp
        except ValueError:
            return False

    def __getitem__(self, key: str) -> Any:
        # Compatibility Shim Layer (Prevenção contra KeyError em infra legada)
        mapping = {
            "qty": self.quantity,
            "exp": self.expiration_date,
            "code": self.code,
            "product": self.product_id,
            "cost": self.cost_per_unit
        }
        
        if key in mapping:
            return mapping[key]
            
        if hasattr(self, key):
            return getattr(self, key)
            
        return None
