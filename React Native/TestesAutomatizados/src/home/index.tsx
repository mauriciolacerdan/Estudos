import { useState, useEffect } from "react";
import {
  StyleSheet,
  Text,
  View,
  TouchableOpacity,
  Button,
  TextInput,
  Image,
} from "react-native";
import api from "../services/api";
import { Pratica } from "../praticando/pratica";
interface GameProp {
  title: string;
  image_url: string;
}
import { useNavigation } from "@react-navigation/native";
import { StackParamList } from "../../App";
import { NativeStackNavigationProp } from "@react-navigation/native-stack";

// title é opcional para que os testes possam renderizar <Home /> sem props
export default function Home({ title }: { title?: string }) {
  const [counter, setCounter] = useState(0);
  const [showMessage, setShowMessage] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [user, setUser] = useState("");
  const navigation = useNavigation<NativeStackNavigationProp<StackParamList>>();

  /* Teste Mensagem */
  function handleShowMessage() {
    // Atualização funcional evita usar um valor "antigo" do estado dentro do timeout
    setTimeout(() => {
      setShowMessage((prev) => !prev);
    }, 1000);
  }

  /* Teste login */
  function handleLogin(email: string, password: string) {
    if (email === "teste@teste.com" && password === "123123") {
      setUser("Login autorizado!");
    }
  }

  /* Teste requisições http */
  const [game, setGame] = useState<GameProp | null>(null);
  const [errorMsg, setErrorMsg] = useState("");
  useEffect(() => {
    async function fetchGame() {
      try {
        const response = await api.get("/next-api/?api=game&id=15");
        setGame({
          title: response.data.title,
          image_url: response.data.image_url,
        });
      } catch (err) {
        setErrorMsg("Erro ao buscar dados");
      }
    }
    fetchGame();
  }, []);
  async function handleFetchGame() {
    try {
      const response = await api.get("/next-api/?api=game&id=2");
      setGame({
        title: response.data.title,
        image_url: response.data.image_url,
      });
    } catch (err) {
      setErrorMsg("Erro ao buscar dados");
    }
  }

  return (
    <View style={styles.container}>
      {/* Texto recebido por props (testado em "Componente Título") */}
      <Text style={styles.text}>{title}</Text>

      <Text style={styles.title}>App Contador</Text>

      {/* Contador: o testID permite localizar o elemento nos testes */}
      <View style={styles.counterArea}>
        <TouchableOpacity onPress={() => setCounter(counter - 1)}>
          <Text>-</Text>
        </TouchableOpacity>
        <Text testID="counter">{counter}</Text>
        <TouchableOpacity onPress={() => setCounter(counter + 1)}>
          <Text>+</Text>
        </TouchableOpacity>
      </View>

      {/* Mensagem: muda após 1 segundo (testada com timers falsos) */}
      <View>
        <Text testID="message">
          {showMessage ? "Bem vindo Matheus" : "Aguardando..."}
        </Text>
        <Button title="Acessar" onPress={handleShowMessage} />
      </View>

      {/* Formulário de login */}
      <View style={styles.containerb}>
        <TextInput
          placeholder="Digite seu email"
          style={styles.input}
          value={email}
          onChangeText={setEmail}
        />
        <TextInput
          placeholder="Digite sua senha"
          style={styles.input}
          value={password}
          onChangeText={setPassword}
          secureTextEntry
        />
        <Button title="Login" onPress={() => handleLogin(email, password)} />
        {user !== "" && <Text>{user}</Text>}
      </View>

      {/* Teste requisições http */}
      <View>
        {game && (
          <>
            <Image
              testID="avatarGame"
              source={{ uri: game.image_url }}
              style={{ width: 70, height: 70, borderRadius: 99 }}
            />
            <Text>{game.title}</Text>
          </>
        )}
        <Button title="Mudar game" onPress={handleFetchGame} />
        {errorMsg !== "" && <Text>{errorMsg}</Text>}
      </View>

      {/* Pratica */}
      <Pratica handleGetUser={() => console.log("Clicou")} />

      {/* Teste navigation */}
      <Button
        title="Perfil"
        onPress={() =>
          navigation.navigate("profile", { name: "Maurício Lacerda" })
        }
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#fff",
    alignItems: "center",
    justifyContent: "center",
  },
  title: {
    fontSize: 24,
    marginTop: 14,
    fontWeight: "bold",
  },
  counterArea: {
    flexDirection: "row",
    gap: 14,
    marginTop: 14,
    marginBottom: 14,
  },
  text: {
    fontSize: 28,
    color: "red",
    marginBottom: 20,
  },
  containerb: {
    marginTop: 24,
    width: "90%",
    gap: 8,
  },
  input: {
    borderWidth: 1,
    padding: 4,
  },
});
