import pytest
import uiautomator2 as u2
PACKAGE = "com.caniwebview.android"

@pytest.fixture(scope="session")
def device():
    """Conecta ao dispositivo Android via ADB (usa o primeiro disponível)."""
    d = u2.connect()
    yield d

@pytest.fixture
def app(device):
    device.app_clear(PACKAGE)   # 1. apaga os dados (limpa tudo)
    device.app_start(PACKAGE)   # 2. abre o app
    device.app_wait(PACKAGE, front=True, timeout=10)  # 3. espera o app aparecer
    yield device
    device.app_stop(PACKAGE)    # 4. fecha o app no fim do teste