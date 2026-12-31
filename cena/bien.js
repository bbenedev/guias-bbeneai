const texto = "05/03/2027";

const [dia, mes, anio] = texto.split("/");
const cena = new Date(anio, mes - 1, dia);

console.log(cena.toLocaleDateString("es",
  { day: "numeric", month: "long" }));
