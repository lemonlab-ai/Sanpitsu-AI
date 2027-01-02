const $ = (id) => document.getElementById(id),
  dialog = $("dialog"),
  tabs = [...document.querySelectorAll("#modes button")];
let at = 26;
function view(a, m, n = -1) {
  if (m !== 3)
    return '<img loading="lazy" alt="' + a.c + '" src="' + a.pics[m] + '">';
  return (
    '<svg viewBox="0 0 256 256"><g transform="' +
    a.tf +
    '">' +
    a.paths
      .map(
        (d, i) =>
          '<path d="' +
          d +
          '" ' +
          (i === n
            ? 'fill="#b33e27"'
            : n >= 0 && i > n
              ? 'opacity=".12"'
              : "") +
          "/>",
      )
      .join("") +
    "</g></svg>"
  );
}
const books = {
  wen: [D, "文徵明書　／　題名 10 字　正文 260 字　落款 24 字"],
  shi: [SHI, "施世昱書　／　題名 8 字　正文 260 字　卷尾重題 8 字"],
  hongyi: [HONGYI, "弘一法師（李叔同）書　／　題名 8 字　正文 260 字　書頁 141–144"],
};
let records, tiles, titleLength, isWen, currentMode = 2;
function switchBook(key) {
  const [data, credit] = books[key];
  records = data;
  isWen = key === "wen";
  titleLength = isWen ? 10 : 8;
  $("credit").textContent = credit;
  document.querySelector("h1").textContent = data.slice(0, titleLength).map(a => a.c).join("");
  $("wenNote").hidden = !isWen;
  $("photoNote").hidden = isWen;
  $("strokeLabel").hidden = !isWen;
  tabs[3].textContent = isWen ? "硬筆" : "字型輪廓";
  document.querySelectorAll("#editions button").forEach(b => {
    b.classList.toggle("active", b.dataset.book === key);
    b.setAttribute("aria-pressed", String(b.dataset.book === key));
  });
  const width = 1 + Math.max(...data.map(a => a.col));
  $("grid").replaceChildren();
  $("grid").style.gridTemplateColumns = "repeat(" + width + ", minmax(0,1fr))";
  tiles = data.map((a, i) => {
    let b = document.createElement("button");
    b.title = i + 1 + " · " + a.c;
    b.setAttribute("aria-label", b.title);
    b.style.gridColumn = width - a.col;
    b.style.gridRow = a.row + 1 + (isWen && a.col >= 20 ? 2 : 0);
    b.onclick = () => select(i);
    $("grid").append(b);
    return b;
  });
  mode(currentMode);
  $("wrap").scrollLeft = 0;
}
document.querySelectorAll("#editions button").forEach(b => {
  b.onclick = () => switchBook(b.dataset.book);
});
function mode(m) {
  currentMode = m;
  tabs.forEach(
    (b, i) =>
      b.setAttribute("aria-pressed", String(i === m)) ||
      b.classList.toggle("active", i === m),
  );
  tiles.forEach((b, i) => (b.innerHTML = view(records[i], m)));
}
tabs.forEach((b, i) => (b.onclick = () => mode(i)));
switchBook("wen");
$("size").oninput = (e) => {
  let s = e.target.value;
  $("grid").style.width = s + "%";
  $("grid").style.minWidth = 9.2 * s + "px";
};
$("tone").oninput = (e) => ($("grid").style.opacity = e.target.value / 100);
function select(i) {
  at = (i + records.length) % records.length;
  const a = records[at];
  $("title").textContent =
    a.c +
    "　" +
    (at < titleLength
      ? "題名 " + (at + 1)
      : at < titleLength + 260
        ? "正文 " + (at - titleLength + 1)
        : (isWen ? "落款 " : "卷尾重題 ") + (at - titleLength - 259));
  $("desc").textContent =
    "右起第 " +
    (a.col + 1) +
    " 欄  ·  第 " +
    (a.row + 1) +
    " 字　｜　" +
    a.method;
  $("proof").innerHTML = tabs
    .map(
      (t, m) =>
        '<figure><div id="v' +
        m +
        '">' +
        view(a, m) +
        "</div><figcaption>" +
        t.textContent +
        "</figcaption></figure>",
    )
    .join("");
  $("steps").replaceChildren();
  for (let n = -1; isWen && n < a.paths.length; n++) {
    let b = document.createElement("button");
    b.textContent = n < 0 ? "全部" : n + 1;
    b.classList.toggle("active", n < 0);
    b.onclick = () => {
      $("v3").innerHTML = view(a, 3, n);
      for (let item of $("steps").children)
        item.classList.toggle("active", item === b);
    };
    $("steps").append(b);
  }
  $("dup").hidden = !records.some((d, k) => k !== at && d.c === a.c);
  if (!dialog.open) dialog.showModal();
}
$("dup").onclick = () => {
  for (let k = 1; k < records.length; k++)
    if (records[(at + k) % records.length].c === records[at].c) return select(at + k);
};
$("prev").onclick = () => select(at - 1);
$("next").onclick = () => select(at + 1);
$("exit").onclick = () => dialog.close();
$("open").onclick = () => select(records.findIndex(a => a.c === "五"));
$("begin").onclick = () => select(titleLength);
dialog.onkeydown = (e) => {
  if (e.key === "ArrowLeft") select(at - 1);
  if (e.key === "ArrowRight") select(at + 1);
};
