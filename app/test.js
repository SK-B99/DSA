import http from 'k6/http';
import { check } from 'k6';

export const options = {
    vus: 10,          // 10 virtual users
    duration: '10s',  // run for 10 seconds
};

export default function () {

    // generate a large list
    let numbers = [];
    for (let i = 1; i <= 1000; i++) {
        numbers.push(i);
    }

    let payload = JSON.stringify({
        numbers: numbers,
        target: 1500
    });

    let params = {
        headers: {
            'Content-Type': 'application/json',
        },
    };

    let res = http.post(
        'http://127.0.0.1:8000/find-pairs',
        payload,
        params
    );

    check(res, {
        'status was 200': (r) => r.status === 200,
    });
}
