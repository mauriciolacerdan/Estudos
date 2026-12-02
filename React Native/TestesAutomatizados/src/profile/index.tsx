import { View, Text, StyleSheet, Button } from "react-native";
import type { StackParamList } from "../../App";
import type { NativeStackNavigationProp } from "@react-navigation/native-stack";
import { useNavigation } from "@react-navigation/native";
import { useRoute } from "@react-navigation/native";
import type { RouteProp } from "@react-navigation/native";

type UserRouteProps = RouteProp<StackParamList, "profile">;

export function Profile() {
  const navigation = useNavigation<NativeStackNavigationProp<StackParamList>>();
  const route = useRoute<UserRouteProps>();

  return (
    <View style={styles.container}>
      <Text>Página de perfil.</Text>
      <Text>{route.params.name}</Text>

      <Button title="Voltar" onPress={() => navigation.goBack()} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
  },
});
