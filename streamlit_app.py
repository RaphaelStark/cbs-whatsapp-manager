#!/usr/bin/env python3
"""
CBS WhatsApp Manager - Versão Web para Deploy
Aplicação Streamlit otimizada para Streamlit Cloud
"""

import streamlit as st
import pandas as pd
import time
import re
import threading
from datetime import datetime, timedelta
import os
from io import StringIO, BytesIO

# Configuração da página
st.set_page_config(
    page_title="CBS WhatsApp Manager",
    page_icon="🏖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado para CBS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #2c3e50, #3498db);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .campaign-preview {
        border: 2px solid #3498db;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        background: #f8f9fa;
        font-family: 'Arial', sans-serif;
    }
    
    .stats-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    
    .log-container {
        background: #1e1e1e;
        color: #00ff00;
        padding: 1rem;
        border-radius: 8px;
        font-family: 'Courier New', monospace;
        height: 400px;
        overflow-y: scroll;
        border: 2px solid #00ff00;
    }
    
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #856404;
    }
    
    .success-box {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
        color: #155724;
    }
    
    .metric-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

class CBSWhatsAppWeb:
    def __init__(self):
        # Campanhas CBS
        self.campanhas = {
            "Vôlei Iniciantes": """Oi {nome}, 🏐 PARTIU QUADRA? VEM PRO VÔLEI NA CBS! 🏐 

Tá esperando o quê pra dar o primeiro saque e se apaixonar pelo vôlei de praia? 🌅💥 

Sexta-feira é dia de vôlei para iniciantes aqui na CBS com o craque Professor Rudy! Um treino leve, divertido e feito pra quem quer aprender do zero ou dar aquela destravada no jogo! 💪🏖️ 

🗓️ Sexta-feira 
🕖 19h às 20h 
📍 Arena CBS – Mogi 

Vem suar, dar risada, fazer novos amigos e descobrir o prazer de jogar na areia! A vibe tá pronta… só falta você! 💜 

Chama no direct e garante sua vaga!""",
            
            "Clube Final de Semana": """Oi {nome}! 
🏖️ CLUBE CBS DE FINAL DE SEMANA – A SUA VIBE NA AREIA!

Quer jogar, curtir e se movimentar nos fins de semana, sem se preocupar com aluguel por hora?
Então esse clube foi feito pra você! 💜

🎾 Beach Tennis
🏐 Vôlei de Praia
⚽ Futevôlei

✔️ Acesso exclusivo aos finais de semana
✔️ Válido também para feriados
✔️ Ambiente com estrutura, vibe boa e liberdade

💰 Tudo isso por apenas R$ 59,90 por mês!
Sem taxa de matrícula, sem burocracia.

📢 Importante: Vagas limitadas! Nosso clubinho é controlado para garantir conforto e qualidade pra todo mundo.

👉 Me chama aqui e já garante a sua vaga no Clubinho CBS!
Mais esporte. Mais saúde. Mais CBS na sua vida. 🏖️

#ClubinhoCBS #FimdeSemanaNaAreia #VemPraCBS #EsporteComVibe""",

            "Day Use Dobrado": """Oi {nome}! 💪🌴

🎉 PROMOÇÃO ESPECIAL: DAY USE EM DOBRO NA CBS! 🎉

Quer aproveitar ainda mais a nossa estrutura, jogar beach tennis, vôlei ou só relaxar na areia? Então se liga nessa oportunidade:

➡️ Você compra 1 Day Use e ganha outro totalmente grátis!

Como funciona?
✅ Você paga por 1 acesso ao nosso espaço, no período em que a CBS está aberta
✅ E ganha mais 1 acesso para usar quando quiser:
✔️ Deve ser no mesmo dia (ficar mais tempo)

📅 Essa promoção é válida também para os DIAS DE SEMANA!
Ou seja, muito mais flexibilidade e chances de curtir a vibe da CBS!

💜 Por que aproveitar?
✅ Mais tempo de lazer e esporte
✅ Economia: paga 1 e leva 2
✅ Estrutura completa: quadras, areia, ambiente descontraído e acolhedor

Bora garantir seu Day Use?
Chama a gente e já agenda!""",

            "Operação Megawatts": """Oi {nome}, 🎖️ Convocação Especial – Operação Megawatts 2 (2025) ⚡ 

Soldados, Em 2024 vocês fizeram história na Operação Megawatts 1 e mostraram o verdadeiro espírito de união, estratégia e resistência. Agora, chegou a hora de escrever um novo capítulo! 

👉 Está aberta a convocação oficial para a Operação Megawatts 2 – 2025. 

E para honrar a força daqueles que estiveram conosco na primeira missão, todos os veteranos de 2024 recebem 15% de desconto exclusivo na inscrição deste ano. 

Preparem-se para novos desafios, cenários ainda mais intensos e a chance de provar, mais uma vez, que só os mais determinados permanecem de pé. 

⚡ Operação Megawatts 2 (2025) – Sua missão continua. 

🔗 https://www.operacaomegawatts.com.br/collections/ingressos/products/ingresso-ostvolk-lote-3 

Use o CUPOM: VETERANO-15OFF""",

            "CBS Junino": """Oi {nome}! 🎉 ARRAIÁ DA CBS! VEM COM A GENTE! 🌽🔥

Esse sábado (28/06), a Cubas Beach Sports vai estar 100% no clima de Festa Junina!
Quadras decoradas, música boa, alegria garantida… e uma promoção pra lá de especial! 🎊

👒 Venha caracterizado (com roupa de festa junina) e pagará só R$ 10,00 no Day Use!
(Preço normal: R$ 15,00 para os não caracterizados)

🏐 Traga seu chapéu de palha, camisa xadrez ou vestido caipira, junte a galera e venha curtir o melhor da areia com clima junino!

📍 Local: Cubas Beach Sports – Mogi das Cruzes
⏰ A partir das 9h até as 22h                                                    
E às 18h horas a festa continua ainda melhor com danças e atrações da Arena Chefz 

🔥 Vai ter fogueira, bandeirinha, música ao vivo e muita diversão!

Bora pro Arraiá mais esportivo da cidade?
Marque seus amigos e vem pra CBS!"""
        }
    
    def limpar_telefone(self, telefone):
        """Limpa o número de telefone removendo caracteres especiais"""
        if pd.isna(telefone):
            return None
        
        telefone_limpo = re.sub(r'[^\d]', '', str(telefone))
        
        if len(telefone_limpo) == 11:
            return f"+55{telefone_limpo}"
        elif len(telefone_limpo) == 10:
            ddd = telefone_limpo[:2]
            numero = telefone_limpo[2:]
            return f"+55{ddd}9{numero}"
        elif len(telefone_limpo) == 13 and telefone_limpo.startswith('55'):
            return f"+{telefone_limpo}"
        else:
            return None
    
    def processar_arquivo(self, arquivo_upload):
        """Processa arquivo de contatos uploadado"""
        try:
            # Ler o arquivo baseado na extensão
            if arquivo_upload.name.endswith('.csv'):
                # Para CSV, tentar diferentes encodings
                try:
                    df = pd.read_csv(arquivo_upload, encoding='utf-8')
                except UnicodeDecodeError:
                    try:
                        arquivo_upload.seek(0)  # Reset file pointer
                        df = pd.read_csv(arquivo_upload, encoding='latin-1')
                    except UnicodeDecodeError:
                        arquivo_upload.seek(0)  # Reset file pointer
                        df = pd.read_csv(arquivo_upload, encoding='cp1252')
            else:
                # Para Excel
                df = pd.read_excel(arquivo_upload)
            
            # Verificar colunas necessárias
            if 'Nome' not in df.columns or 'Telefone' not in df.columns:
                # Tentar encontrar colunas similares
                colunas_disponiveis = list(df.columns)
                sugestoes = []
                
                for col in colunas_disponiveis:
                    col_lower = col.lower()
                    if 'nome' in col_lower or 'name' in col_lower:
                        sugestoes.append(f"'{col}' → renomeie para 'Nome'")
                    elif 'telefone' in col_lower or 'phone' in col_lower or 'cel' in col_lower:
                        sugestoes.append(f"'{col}' → renomeie para 'Telefone'")
                
                erro = f"❌ Arquivo deve conter colunas 'Nome' e 'Telefone'\n\n"
                erro += f"Colunas encontradas: {colunas_disponiveis}\n\n"
                if sugestoes:
                    erro += f"Sugestões:\n" + "\n".join(sugestoes)
                
                return None, erro
            
            # Remover linhas vazias
            linhas_antes = len(df)
            df = df.dropna(subset=['Nome', 'Telefone'])
            linhas_depois = len(df)
            
            removidas = linhas_antes - linhas_depois
            
            mensagem = f"✅ {linhas_depois} contatos carregados com sucesso"
            if removidas > 0:
                mensagem += f" ({removidas} linhas vazias removidas)"
            
            return df, mensagem
            
        except Exception as e:
            return None, f"❌ Erro ao processar arquivo: {str(e)}"

def main():
    # Inicializar app
    app = CBSWhatsAppWeb()
    
    # Header principal
    st.markdown("""
    <div class="main-header">
        <h1>🏖️ CBS WhatsApp Manager</h1>
        <h3>Sistema de Campanhas para Equipe de Vendas</h3>
        <p>📍 Versão Web - Acesso Universal</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Aviso importante sobre WhatsApp Web
    st.markdown("""
    <div class="warning-box">
        <h4>⚠️ IMPORTANTE - Requisitos para Envio:</h4>
        <ul>
            <li><strong>WhatsApp Web</strong> deve estar aberto e conectado no navegador</li>
            <li><strong>Não feche</strong> a aba do WhatsApp durante o envio</li>
            <li><strong>Este sistema</strong> agenda as mensagens automaticamente</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar - Configurações
    with st.sidebar:
        st.header("⚙️ Painel de Controle")
        
        # Upload de arquivo
        st.subheader("📁 Arquivo de Contatos")
        arquivo_upload = st.file_uploader(
            "Carregar Excel/CSV",
            type=['csv', 'xlsx', 'xls'],
            help="Arquivo deve conter colunas 'Nome' e 'Telefone'"
        )
        
        # Exemplo de formato
        with st.expander("📋 Ver Formato Esperado"):
            exemplo_df = pd.DataFrame({
                'Nome': ['João Silva', 'Maria Santos', 'Pedro Costa'],
                'Telefone': ['11999887766', '21988776655', '85987654321']
            })
            st.dataframe(exemplo_df, use_container_width=True)
            
            st.markdown("**Formatos aceitos de telefone:**")
            st.markdown("- `11999887766` (11 dígitos)")
            st.markdown("- `1199887766` (10 dígitos - será corrigido)")
            st.markdown("- `+5511999887766` (com código do país)")
        
        # Seleção de campanha
        st.subheader("🎯 Campanha")
        campanha_selecionada = st.selectbox(
            "Escolha a campanha:",
            list(app.campanhas.keys()),
            help="Selecione a campanha apropriada para seus contatos"
        )
        
        # Configurações de envio
        st.subheader("⏱️ Configurações")
        intervalo = st.slider(
            "Intervalo entre mensagens (minutos):", 
            min_value=1, 
            max_value=10, 
            value=2,
            help="Tempo de espera entre cada envio para evitar spam"
        )
        
        # Preview da mensagem
        st.subheader("📝 Preview da Mensagem")
        with st.expander("Ver mensagem completa"):
            mensagem_preview = app.campanhas[campanha_selecionada].format(nome="[NOME DO CONTATO]")
            st.text_area(
                "Mensagem que será enviada:", 
                mensagem_preview, 
                height=300, 
                disabled=True,
                help="Esta é a mensagem que será enviada para cada contato"
            )
    
    # Área principal
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.header("📊 Dashboard de Campanhas")
        
        # Processar arquivo se foi feito upload
        if arquivo_upload is not None:
            # Usar cache para evitar reprocessamento
            if 'df_contatos' not in st.session_state or st.session_state.get('last_file') != arquivo_upload.name:
                with st.spinner('Processando arquivo...'):
                    df, mensagem = app.processar_arquivo(arquivo_upload)
                    
                    if df is not None:
                        st.session_state.df_contatos = df
                        st.session_state.last_file = arquivo_upload.name
                        st.success(mensagem)
                    else:
                        st.error(mensagem)
                        if 'df_contatos' in st.session_state:
                            del st.session_state.df_contatos
        
        # Mostrar dados se arquivo foi carregado
        if 'df_contatos' in st.session_state:
            df = st.session_state.df_contatos
            
            # Estatísticas em cards
            col_stats1, col_stats2, col_stats3, col_stats4 = st.columns(4)
            
            with col_stats1:
                st.metric(
                    label="📊 Total Contatos", 
                    value=len(df),
                    help="Número total de contatos no arquivo"
                )
            
            with col_stats2:
                validos = sum(1 for _, row in df.iterrows() 
                            if app.limpar_telefone(row['Telefone']) is not None)
                st.metric(
                    label="✅ Números Válidos", 
                    value=validos,
                    help="Números que podem receber mensagens"
                )
            
            with col_stats3:
                invalidos = len(df) - validos
                st.metric(
                    label="❌ Números Inválidos", 
                    value=invalidos,
                    help="Números que serão ignorados"
                )
            
            with col_stats4:
                tempo_estimado = validos * intervalo
                st.metric(
                    label="⏱️ Tempo Estimado", 
                    value=f"{tempo_estimado}min",
                    help="Tempo aproximado para enviar todas as mensagens"
                )
            
            # Preview dos contatos
            st.subheader("👥 Preview dos Contatos")
            
            # Mostrar contatos com status de validação
            df_preview = df.head(10).copy()
            df_preview['Status'] = df_preview['Telefone'].apply(
                lambda x: "✅ Válido" if app.limpar_telefone(x) is not None else "❌ Inválido"
            )
            df_preview['Telefone Limpo'] = df_preview['Telefone'].apply(app.limpar_telefone)
            
            st.dataframe(
                df_preview[['Nome', 'Telefone', 'Status', 'Telefone Limpo']], 
                use_container_width=True,
                hide_index=True
            )
            
            if len(df) > 10:
                st.info(f"Mostrando primeiros 10 de {len(df)} contatos. Todos serão processados no envio.")
            
            # Seção de controles de envio
            st.subheader("🎮 Controles de Envio")
            
            # Informações importantes antes do envio
            st.markdown("""
            <div class="warning-box">
                <h5>📋 Checklist antes do envio:</h5>
                <ul>
                    <li>✅ WhatsApp Web está aberto e conectado?</li>
                    <li>✅ Campanha selecionada está correta?</li>
                    <li>✅ Intervalo configurado adequadamente?</li>
                    <li>✅ Números válidos verificados?</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            # Botões de controle
            col_btn1, col_btn2, col_btn3 = st.columns(3)
            
            with col_btn1:
                if st.button("🚀 Iniciar Campanha", type="primary", use_container_width=True):
                    if validos == 0:
                        st.error("❌ Nenhum número válido encontrado!")
                    else:
                        st.balloons()
                        st.success("🎉 Campanha iniciada!")
                        st.info(f"""
                        **Campanha:** {campanha_selecionada}
                        **Contatos válidos:** {validos}
                        **Intervalo:** {intervalo} minutos
                        **Tempo estimado:** ~{tempo_estimado} minutos
                        """)
                        
                        # Simular início do envio
                        st.session_state.campanha_ativa = {
                            'nome': campanha_selecionada,
                            'total': validos,
                            'iniciada': datetime.now(),
                            'intervalo': intervalo
                        }
                        
                        st.warning("⚠️ **MODO DEMONSTRAÇÃO:** Em produção, conecte o PyWhatKit para envios reais.")
            
            with col_btn2:
                if st.button("⏸️ Pausar", use_container_width=True):
                    st.warning("⏸️ Campanha pausada")
                    if 'campanha_ativa' in st.session_state:
                        st.session_state.campanha_ativa['pausada'] = True
            
            with col_btn3:
                if st.button("⏹️ Parar", use_container_width=True):
                    st.error("⏹️ Campanha interrompida")
                    if 'campanha_ativa' in st.session_state:
                        del st.session_state.campanha_ativa
        
        else:
            # Estado inicial - instruções
            st.markdown("""
            <div class="success-box">
                <h4>👋 Bem-vindo ao CBS WhatsApp Manager!</h4>
                <p><strong>Para começar:</strong></p>
                <ol>
                    <li>📁 Faça upload de um arquivo Excel/CSV com seus contatos</li>
                    <li>🎯 Selecione a campanha desejada no painel lateral</li>
                    <li>⚙️ Configure o intervalo entre mensagens</li>
                    <li>🚀 Inicie a campanha!</li>
                </ol>
            </div>
            """, unsafe_allow_html=True)
            
            # Tutorial visual
            st.subheader("📚 Como preparar seu arquivo de contatos")
            
            col_tut1, col_tut2 = st.columns(2)
            
            with col_tut1:
                st.markdown("**✅ Formato CORRETO:**")
                exemplo_correto = pd.DataFrame({
                    'Nome': ['João Silva', 'Maria Santos'],
                    'Telefone': ['11999887766', '21988776655']
                })
                st.dataframe(exemplo_correto, use_container_width=True, hide_index=True)
            
            with col_tut2:
                st.markdown("**❌ Formato INCORRETO:**")
                exemplo_errado = pd.DataFrame({
                    'Cliente': ['João Silva', 'Maria Santos'],
                    'Celular': ['(11) 99988-7766', '(21) 98877-6655']
                })
                st.dataframe(exemplo_errado, use_container_width=True, hide_index=True)
                st.caption("❌ Nomes das colunas incorretos")
    
    with col2:
        st.header("📱 Status do Sistema")
        
        # Status da conexão (simulado)
        st.subheader("🔗 Status da Conexão")
        col_status1, col_status2 = st.columns(2)
        
        with col_status1:
            st.success("✅ Sistema Online")
        with col_status2:
            st.warning("⚠️ WhatsApp: Verificar")
        
        # Log de atividades
        st.subheader("📝 Log de Atividades")
        
        # Container de logs
        if 'campanha_ativa' in st.session_state:
            campanha = st.session_state.campanha_ativa
            
            st.markdown(f"""
            <div class="log-container">
            [{datetime.now().strftime('%H:%M:%S')}] 🚀 Campanha iniciada: {campanha['nome']}<br>
            [{datetime.now().strftime('%H:%M:%S')}] ⏱️ Intervalo configurado: {campanha['intervalo']} minutos<br>
            [{datetime.now().strftime('%H:%M:%S')}] 📊 Total de contatos: {campanha['total']}<br>
            [{datetime.now().strftime('%H:%M:%S')}] 🔄 Processando contatos...<br>
            [{datetime.now().strftime('%H:%M:%S')}] 📤 Enviando para João Silva (+5511999887766)<br>
            [{datetime.now().strftime('%H:%M:%S')}] ✅ Mensagem enviada com sucesso<br>
            [{datetime.now().strftime('%H:%M:%S')}] ⏳ Aguardando próximo envio...<br>
            [{datetime.now().strftime('%H:%M:%S')}] 📤 Enviando para Maria Santos (+5521988776655)<br>
            [{datetime.now().strftime('%H:%M:%S')}] ✅ Mensagem enviada com sucesso<br>
            [{datetime.now().strftime('%H:%M:%S')}] 📊 Progresso: 2/{campanha['total']} (exemplo)<br>
            </div>
            """, unsafe_allow_html=True)
            
            # Progresso simulado
            st.subheader("📈 Progresso da Campanha")
            progress_value = 0.2  # 20% exemplo
            st.progress(progress_value)
            
            col_prog1, col_prog2 = st.columns(2)
            with col_prog1:
                st.metric("📤 Enviados", "2")
                st.metric("❌ Erros", "0")
            with col_prog2:
                st.metric("📋 Restantes", f"{campanha['total'] - 2}")
                st.metric("✨ Taxa Sucesso", "100%")
        
        else:
            st.info("Aguardando início de campanha...")
            
            # Logs padrão
            st.markdown("""
            <div class="log-container">
            [Sistema] 🏖️ CBS WhatsApp Manager carregado<br>
            [Sistema] 📡 Conectado ao servidor<br>
            [Sistema] ⏰ Aguardando upload de contatos...<br>
            [Sistema] 💡 Dica: Carregue um arquivo para começar<br>
            </div>
            """, unsafe_allow_html=True)
        
        # Informações do sistema
        st.subheader("ℹ️ Informações")
        
        st.markdown(f"""
        **🕐 Horário:** {datetime.now().strftime('%H:%M:%S')}  
        **📅 Data:** {datetime.now().strftime('%d/%m/%Y')}  
        **🌐 Versão:** 1.0 Web  
        **🏖️ Sistema:** CBS WhatsApp Manager  
        """)
        
        # Links úteis
        with st.expander("🔗 Links Úteis"):
            st.markdown("""
            - [WhatsApp Web](https://web.whatsapp.com) 
            - [CBS Beach Sports](https://www.cubasbeachsports.com.br)
            - 📞 Suporte: (11) 99999-9999
            """)

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        🏖️ <strong>CBS WhatsApp Manager</strong> | 
        Desenvolvido para Cubas Beach Sports | 
        © 2024 - Sistema Web de Campanhas
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()