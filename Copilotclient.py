"""
Módulo de integração com Microsoft Copilot Studio via Direct Line API
Autor: Equipe PMZ Hackathon
"""

import requests
import time
import os
from typing import Tuple, Optional

class CopilotStudioClient:
    """Cliente para integração com Microsoft Copilot Studio via Direct Line"""
    
    def __init__(self, secret_key: str, endpoint: str = None):
        """
        Inicializa o cliente do Copilot Studio
        
        Args:
            secret_key: Secret key do Direct Line
            endpoint: URL base da API (padrão: Direct Line v3)
        """
        self.secret_key = secret_key
        self.endpoint = endpoint or "https://directline.botframework.com/v3/directline"
        self.conversation_id = None
        self.watermark = None
        
    def start_conversation(self) -> bool:
        """
        Inicia uma nova conversa com o bot
        
        Returns:
            bool: True se sucesso, False caso contrário
        """
        try:
            headers = {
                "Authorization": f"Bearer {self.secret_key}"
            }
            
            response = requests.post(
                f"{self.endpoint}/conversations",
                headers=headers
            )
            
            response.raise_for_status()
            data = response.json()
            
            self.conversation_id = data.get('conversationId')
            self.watermark = None
            
            return True
            
        except Exception as e:
            print(f"Erro ao iniciar conversa: {e}")
            return False
    
    def send_message(self, text: str) -> bool:
        """
        Envia mensagem para o bot
        
        Args:
            text: Texto da mensagem
            
        Returns:
            bool: True se enviado com sucesso
        """
        if not self.conversation_id:
            if not self.start_conversation():
                return False
        
        try:
            headers = {
                "Authorization": f"Bearer {self.secret_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "type": "message",
                "from": {
                    "id": "user"
                },
                "text": text
            }
            
            response = requests.post(
                f"{self.endpoint}/conversations/{self.conversation_id}/activities",
                headers=headers,
                json=payload
            )
            
            response.raise_for_status()
            return True
            
        except Exception as e:
            print(f"Erro ao enviar mensagem: {e}")
            return False
    
    def get_messages(self, timeout: int = 10) -> list:
        """
        Obtém mensagens do bot com retry
        
        Args:
            timeout: Tempo máximo de espera em segundos
            
        Returns:
            list: Lista de mensagens do bot
        """
        if not self.conversation_id:
            return []
        
        headers = {
            "Authorization": f"Bearer {self.secret_key}"
        }
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                url = f"{self.endpoint}/conversations/{self.conversation_id}/activities"
                
                if self.watermark:
                    url += f"?watermark={self.watermark}"
                
                response = requests.get(url, headers=headers)
                response.raise_for_status()
                
                data = response.json()
                activities = data.get('activities', [])
                
                # Atualizar watermark
                self.watermark = data.get('watermark')
                
                # Filtrar apenas mensagens do bot
                bot_messages = [
                    activity for activity in activities
                    if activity.get('from', {}).get('id') != 'user'
                    and activity.get('type') == 'message'
                ]
                
                if bot_messages:
                    return bot_messages
                
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Erro ao obter mensagens: {e}")
                time.sleep(0.5)
        
        return []
    
    def send_and_receive(self, text: str, timeout: int = 10) -> Tuple[Optional[str], bool]:
        """
        Envia mensagem e aguarda resposta
        
        Args:
            text: Mensagem a enviar
            timeout: Tempo máximo de espera
            
        Returns:
            Tuple[resposta, sucesso]
        """
        # Enviar mensagem
        if not self.send_message(text):
            return "Erro ao enviar mensagem ao Copilot.", False
        
        # Aguardar resposta
        messages = self.get_messages(timeout)
        
        if not messages:
            return "Não recebi resposta do Copilot. Tente novamente.", False
        
        # Pegar a última mensagem
        last_message = messages[-1]
        response_text = last_message.get('text', '')
        
        return response_text, True
    
    def reset_conversation(self):
        """Reinicia a conversa"""
        self.conversation_id = None
        self.watermark = None


# ========================================
# FUNÇÕES HELPER PARA STREAMLIT
# ========================================

def create_copilot_client() -> Optional[CopilotStudioClient]:
    """
    Cria cliente do Copilot usando variáveis de ambiente ou constantes
    
    Returns:
        CopilotStudioClient ou None se não configurado
    """
    # Tentar obter da variável de ambiente primeiro
    secret_key = os.getenv("COPILOT_SECRET_KEY")
    
    # Se não tiver, tentar constante (para MVP/demo)
    if not secret_key:
        # Cole sua chave aqui para testes
        secret_key = ""  # SUBSTITUA PELA SUA CHAVE
    
    if not secret_key:
        return None
    
    return CopilotStudioClient(secret_key)


def test_connection():
    """Testa conexão com o Copilot Studio"""
    client = create_copilot_client()
    
    if not client:
        print("❌ Secret key não configurada!")
        return False
    
    print("🔄 Testando conexão com Copilot Studio...")
    
    if not client.start_conversation():
        print("❌ Falha ao iniciar conversa")
        return False
    
    print("✅ Conversa iniciada com sucesso!")
    print(f"   Conversation ID: {client.conversation_id}")
    
    # Testar envio de mensagem
    print("🔄 Enviando mensagem de teste...")
    response, success = client.send_and_receive("Olá")
    
    if success:
        print("✅ Resposta recebida:")
        print(f"   {response}")
        return True
    else:
        print("❌ Não recebeu resposta")
        return False


# ========================================
# EXEMPLO DE USO
# ========================================

if __name__ == "__main__":
    """
    Teste rápido da integração
    Execute: python copilot_client.py
    """
    
    print("=" * 50)
    print("TESTE DE INTEGRAÇÃO - COPILOT STUDIO")
    print("=" * 50)
    print()
    
    # Teste de conexão
    if test_connection():
        print()
        print("=" * 50)
        print("✅ INTEGRAÇÃO OK - Pronto para usar!")
        print("=" * 50)
    else:
        print()
        print("=" * 50)
        print("❌ PROBLEMAS NA INTEGRAÇÃO")
        print()
        print("Verifique:")
        print("1. Secret key está configurada?")
        print("2. Bot está publicado no Copilot Studio?")
        print("3. Direct Line está habilitado?")
        print("=" * 50)