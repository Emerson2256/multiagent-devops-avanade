import aio_pika, asyncio, os, json

RABBIT_URL = os.getenv('RABBIT_URL', 'amqp://guest:guest@rabbitmq/')

async def handle(msg: aio_pika.IncomingMessage):
    async with msg.process():
        data = json.loads(msg.body)
        print('Deploying:', data)
        await asyncio.sleep(2)
        print('Done!')

async def main():
    conn = await aio_pika.connect_robust(RABBIT_URL)
    async with conn:
        ch = await conn.channel()
        q = await ch.declare_queue('deploy_queue', durable=True)
        await q.consume(handle)
        print('Deploy agent listening...')
        await asyncio.Future()

if __name__ == '__main__': asyncio.run(main())
