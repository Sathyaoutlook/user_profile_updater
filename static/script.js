document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("editForm");
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const id = document.getElementById("user-id").value;
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;

    const response = await fetch(`/api/user/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, email }),
    });

    if (response.ok) {
      location.reload();
    }
  });
});
