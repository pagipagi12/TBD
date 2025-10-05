from bot import run
import keep_alive
keep_alive.app.run(host='0.0.0.0', port=8080)

if __name__ == "__main__":
    run()