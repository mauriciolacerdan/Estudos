/*
NOTIFICAÇÕES LOCAIS NO REACT NATIVE

BIBLIOTECA
O Notifee (@notifee/react-native) foi arquivado em abril de 2026 e não recebe
mais manutenção. Aqui usamos o react-native-notify-kit, um fork da comunidade
com a mesma API. Ele exige React Native 0.73+ e a Nova Arquitetura.
Outra opção, principalmente com Expo: expo-notifications.

INSTALAÇÃO (CLI)
  npm install react-native-notify-kit
  iOS (somente no Mac): cd ios && pod install
Depois, gere o app novamente (há código nativo).

EXPO
Não funciona no Expo Go: é preciso um development build (npx expo run:android).
Confira no README da biblioteca se há configurações extras.

ARQUIVOS
  index.js          -> eventos com o app em segundo plano ou fechado
  Notificações.tsx  -> permissão, envio, agendamento e eventos com o app aberto
*/

// ===================================================== index.js =====================================================
/**
 * @format
 */
import { AppRegistry } from "react-native";
import notifee, { EventType } from "react-native-notify-kit";
import App from "./App"; // ajuste para o caminho do seu componente
import { name as appName } from "./app.json";
// Eventos com o app em segundo plano ou fechado.
// Deve ficar fora de qualquer componente e antes do registerComponent,
// pois o sistema pode executar o JavaScript sem montar a tela.
notifee.onBackgroundEvent(async ({ type, detail }) => {
  const { notification } = detail;
  if (type === EventType.PRESS) {
    console.log("Tocou na notificação:", notification?.id);

    // Remove só a notificação exibida, sem cancelar as próximas repetições
    if (notification?.id) {
      await notifee.cancelDisplayedNotification(notification.id);
    }
  }
});
AppRegistry.registerComponent(appName, () => App);

// ===================================================== Notificações.tsx =====================================================
import { useEffect, useState } from "react";
import { View, Text, StyleSheet, Button } from "react-native";
import notifee, {
  AuthorizationStatus,
  EventType,
  AndroidImportance,
  TriggerType,
  RepeatFrequency,
  type TimestampTrigger,
} from "react-native-notify-kit";

// IDs fixos permitem atualizar ou cancelar uma notificação depois.
// Repetir um ID substitui a notificação anterior.
const CANAL_ID = "lembrete";
const NOTIFICACAO_IMEDIATA_ID = "lembrete-imediato";
const NOTIFICACAO_AGENDADA_ID = "lembrete-agendado";

// Canal: obrigatório no Android 8+ e visível nas configurações do app.
// Depois de criado, som, vibração e importância não mudam pelo código
// (para testar mudanças, use outro ID ou reinstale o app).
function criarCanal() {
  return notifee.createChannel({
    id: CANAL_ID,
    name: "Lembretes",
    vibration: true,
    importance: AndroidImportance.HIGH, // aparece no topo da tela
  });
}

export default function App() {
  // Começa em false: só liberamos após o usuário autorizar.
  const [temPermissao, setTemPermissao] = useState(false);

  // ===== PERMISSÃO =====
  useEffect(() => {
    async function pedirPermissao() {
      const settings = await notifee.requestPermission();
      // >= AUTHORIZED inclui a permissão provisória do iOS
      const autorizado =
        settings.authorizationStatus >= AuthorizationStatus.AUTHORIZED;
      setTemPermissao(autorizado);
      console.log(autorizado ? "Permissão concedida" : "Permissão negada");
    }
    pedirPermissao();
  }, []);

  // ===== EVENTOS COM O APP ABERTO (foreground) =====
  useEffect(() => {
    // O retorno é a função que remove o listener ao desmontar o componente
    return notifee.onForegroundEvent(({ type, detail }) => {
      switch (type) {
        case EventType.DISMISSED: // usuário descartou a notificação
          console.log("Notificação descartada");
          break;
        case EventType.PRESS: // usuário tocou na notificação
          console.log("Título:", detail.notification?.title);
          console.log("Corpo:", detail.notification?.body);
          break;
      }
    });
  }, []);

  // ===== APP ABERTO PELO TOQUE NA NOTIFICAÇÃO =====
  // Útil para, por exemplo, navegar até uma tela específica.
  useEffect(() => {
    notifee.getInitialNotification().then((inicial) => {
      if (inicial) {
        console.log("App aberto por:", inicial.notification.title);
      }
    });
  }, []);

  // ===== NOTIFICAÇÃO IMEDIATA =====
  async function enviarNotificacao() {
    if (!temPermissao) {
      console.log("Sem permissão para notificar");
      return;
    }
    const channelId = await criarCanal();
    await notifee.displayNotification({
      id: NOTIFICACAO_IMEDIATA_ID,
      title: "Estudar programação!",
      body: "Lembrete para estudar React Native amanhã!",
      android: {
        channelId,
        pressAction: { id: "default" }, // abre o app ao tocar
      },
    });
  }

  // ===== NOTIFICAÇÃO AGENDADA =====
  async function agendarNotificacao() {
    if (!temPermissao) {
      console.log("Sem permissão para notificar");
      return;
    }
    // O canal precisa existir antes, mesmo que nada tenha sido enviado ainda
    const channelId = await criarCanal();
    const trigger: TimestampTrigger = {
      type: TriggerType.TIMESTAMP,
      timestamp: Date.now() + 60 * 1000, // daqui a 1 minuto (em ms)
      // repeatFrequency: RepeatFrequency.DAILY, // HOURLY, DAILY, WEEKLY...
    };
    // Android 12+: horário exato exige a permissão "Alarmes e lembretes"
    // (SCHEDULE_EXACT_ALARM). Sem ela, a notificação pode atrasar.
    try {
      const id = await notifee.createTriggerNotification(
        {
          id: NOTIFICACAO_AGENDADA_ID,
          title: "Lembrete de estudo",
          body: "Hora de estudar JavaScript!",
          android: {
            channelId,
            pressAction: { id: "default" },
          },
        },
        trigger,
      );
      console.log("Notificação agendada:", id);
    } catch (error) {
      console.log("Erro ao agendar:", error);
    }
  }

  // ===== LISTAR AGENDADAS =====
  // Mostra só as pendentes (agendadas), não as imediatas.
  async function listarNotificacoes() {
    const ids = await notifee.getTriggerNotificationIds();
    console.log("Agendadas:", ids);
  }

  // ===== CANCELAR =====
  // Remove a agendada (pendente ou já exibida), inclusive as repetições.
  async function cancelarNotificacao() {
    await notifee.cancelNotification(NOTIFICACAO_AGENDADA_ID);
    console.log("Notificação cancelada");
  }

  return (
    <View style={styles.container}>
      <Text>App de Notificações</Text>
      <Button title="Enviar notificação" onPress={enviarNotificacao} />
      <Button title="Agendar notificação" onPress={agendarNotificacao} />
      <Button title="Listar agendadas" onPress={listarNotificacoes} />
      <Button title="Cancelar agendada" onPress={cancelarNotificacao} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: "center",
    alignItems: "center",
    gap: 12,
  },
});
