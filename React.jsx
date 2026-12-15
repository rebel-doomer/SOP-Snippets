// =============================================================== //
// =============================================================== //
function ClassCard({ taxon, isObserved, onToggleObserved }) {
  return (
    <button
      type="button"
      className={isObserved ? "taxon-btn active" : "taxon-btn"}
      onClick={function () {
        onToggleObserved(taxon.id);
      }}
    >
      {isObserved ? "Observed" : "Mark observed"}
    </button>
  );
}

function PhylumList({ taxa, observedIds, onToggleObserved }) {
  return (
    <div>
      {taxa.map(function (taxon) {
        const isObserved = observedIds.includes(taxon.id);
        return (
          <ClassCard
            key={taxon.id}
            taxon={taxon}
            isObserved={isObserved}
            onToggleObserved={onToggleObserved}
          />
        );
      })}
    </div>
  );
}
// =============================================================== //
// =============================================================== //

// removes the rat from mammals if it is already there, or adds it if it is not.
function toggleAnimal(rat) {
  if (mammals.includes(rat)) {
    const rodents = mammals.filter(function (animal) {
      return animal !== rat;
    });
    setMammals(rodents);
  } else {
    const rodents = [...mammals, rat];
    setMammals(rodents);
  }
}

// Passing props down through a middle component (App → AnimalList → AnimalCard)
function AnimalList({ zoo, mammals, onToggleAnimal }) {
  return (
    <div className="animal-list">
      {zoo.map(function (creature) {
        const isMammal = mammals.includes(creature.id);

        return (
          <AnimalCard
            key={creature.id}
            creature={creature}
            isMammal={isMammal}
            onToggleAnimal={onToggleAnimal}
          />
        );
      })}
    </div>
  );
}

// =============================================================== //
// =============================================================== //
// removes the rat from mammals if it is already there, or adds it if it is not.
function toggleAnimal(rat) {
  if (mammals.includes(rat)) {
    const rodents = mammals.filter(function (animal) {
      return animal !== rat;
    });
    setMammals(rodents);
  } else {
    const rodents = [...mammals, rat];
    setMammals(rodents);
  }
}
// =============================================================== //
// =============================================================== //
  // removes the ID if it is already in the list, or adds it if it is not.
function toggleFavorite(id) {
    if (selectedIds.includes(id)) {
      const updatedIds = selectedIds.filter(function (currentId) {
        return currentId !== id;
      });
      setCarIds(updatedIds);
    } else {
      const updatedIds = [...selectedIds, id];
      setCarIds(updatedIds);
    }
  }

// =============================================================== //
// =============================================================== //
import { formatPrice, formatKm, fuelIcon } from '../utils/format.js'

// todo this is a component which should accept a prop named `car`.
function CarCard({ car }) {
    return (
        <article className="car-card">
        <div className="car-image" style={{ background: car.color }}>
{fuelIcon(car.fuel)}
        </div>
            <div className="car-body">
                <h3>{car.brand} {car.model}
        </h3>
                <p className="car-meta">{car.year} · {formatKm(car.km)}
        </p>
                <span className="badge">{car.fuel}
        </span>
                <p className="car-price"> {formatPrice(car.price)}
                </p>
            </div>
        </article>
    );
};
export default CarCard;

// =============================================================== //
// =============================================================== //
import CarCard from './CarCard' // component now receives the full array of cars.

// this component accepts a `cars` prop (the entire list).
function CarList({ cars, favoriteIds, onToggleFavorite }) { // // Passing props down through a middle component (App → CarList → CarCard). Receiving from App (the function parameters), App passes favoriteIds and onToggleFavorite into <CarList .../>, and CarList catches them here. CarList doesn't use onToggleFavorite itself—it just holds onto it to hand off.
    return (
        <div className="car-list"> {/* this renders the grid container */}
        {/* Note: inside this <div>, render the CarCard for each car in the array.
        it is looping by using the built-in .map()

        for each item in array:
            return a Component(key = item.id, item = item)

        Passes two props to each <CarCard/>:
    key={car.id} (React needs a unique key on every item created inside .map() so it doesn't throw a console warning).
    car={car} (passes the current car object into CarCard, just like car={cars[0]} would of in trin 2).*/}

        {cars.map(function (car) {// Passing down to CarCard (inside .map())
            const isFavorite = favoriteIds.includes(car.id);

            return (
                <CarCard
                    key={car.id}
                    car={car}
                    isFavorite={isFavorite}
                    onToggleFavorite={onToggleFavorite}
                />
            ); // above Here, CarList checks isFavorite for that specific car and forwards both isFavorite and onToggleFavorite as props onto <CarCard/>.
        })}
        </div>
    );
}

export default CarList;

// =============================================================== //
// =============================================================== //
import { useState } from 'react';
import Header from './components/Header'
import cars from './data/cars.js'
import CarList from './components/CarList' // Import CarList component

// Dette er jeres hovedkomponent. Alt det I ser i browseren starter herfra.
// Følg opgavebeskrivelsen i README.md – trin for trin.

/* todo Pass down the necessary data: `App` → `CarList` → `CarCard`.
todo CarCard needs to know whether the car is a favorite (`isFavorite`) and
todo must have a function it can call when clicked (`onToggleFavorite`).
todo At the bottom of `car-body`, add a `<div className="car-actions">` containing a button:
Not a favorite: `className="favorite-btn"`, text "🤍 Add to favorites"
Favorite: `className="favorite-btn active"`, text "❤️ Favorite"

todo The `Header` should accept a prop called `favoriteCount` and display `<span className="favorite-count">❤️ 2 favorites</span>`.
*/

function App() {
  // a state to hold a list of IDs for favorite cars, starts out as an empty list
  const [selectedIds, setCarIds] = useState([]);

  // removes the ID if it is already in the list, or adds it if it is not.
function toggleFavorite(id) {
    if (selectedIds.includes(id)) {
      const updatedIds = selectedIds.filter(function (currentId) {
        return currentId !== id;
      });
      setCarIds(updatedIds);
    } else {
      const updatedIds = [...selectedIds, id];
      setCarIds(updatedIds);
    }
  }
 
// Passing props down through a middle component (App → CarList → CarCard)
function CarList({ cars, favoriteIds, onToggleFavorite }) {
  return (
    <div className="car-list">
      {cars.map(function (car) {
        const isFavorite = favoriteIds.includes(car.id);

        return (
          <CarCard
            key={car.id}
            car={car}
            isFavorite={isFavorite}
            onToggleFavorite={onToggleFavorite}
          />
        );
      })}
    </div>
  );
}

// Triggering a handler with an ID on onClick Wrap the function call inside an anonymous function (() => ... or function () { ... }) so it runs when clicked rather than immediately during render.
/*
function ClickableRow({ id, onSelect }) {
  return (
    <button
      onClick={function () {
        onSelect(id);
      }}
    >
      Toggle
    </button>
  );
}
*/

// Receiving a count prop in a header component
/*function TopBar({ count }) {
  return (
    <header>
      <span className="count-badge">{count} items</span>
    </header>
  );
}*/




  return (
    <div className="app">
      <Header />
      {/* adding the line below so that the count comes dynamically from cars.length */}
      <p className="result-count">Viser {cars.length} biler</p>
      <CarList cars={cars}/>
    </div>
  )
}

export default App

// =============================================================== //
// =============================================================== //
function toggleFavorite(id) {
    if (selectedIds.includes(id)) {
      const updatedIds = selectedIds.filter(function (currentId) {
        return currentId !== id;
      });
      setCarIds(updatedIds);
    } else {
      const updatedIds = [...selectedIds, id];
      setCarIds(updatedIds);
    }
  }
// =============================================================== //
// =============================================================== //
<div>
        for each item in array:
            return a Component(key = item.id, item = item)

</div>

function CarList({ cars }) {
  return (
    <div className="car-list">
      {cars.map((car) => (
        <CarItem key={car.id} car={car} />
      ))}
    </div>
  );
}

function CarList({ cars }) {
  return (
    <div className="car-list">
      {cars.map(function (car) {
        return <CarItem key={car.id} car={car} />;
      })}
    </div>
  );
}
// =============================================================== //
// =============================================================== //
import CarCard from './CarCard' // component now receives the full array of cars.

// this component accepts a `cars` prop (the entire list).
function CarList({ cars }) {
    return (
        <div className="car-list"> {/* this renders the grid container */}
        {/* todo loop: inside this <div>, render CarCard for each car in the array. it is looping with .map()

        for each item in array:
            return a Component(key = item.id, item = item)

        todo: Pass two props to each <CarCard/>:
    key={car.id} (React needs a unique key on every item created inside .map() so it doesn't throw a console warning).
    car={car} (passes the current car object into CarCard, just like car={cars[0]} did in Step 2).*/}
       
        </div>
    );
}

export default CarList; // todo update src/App.jsx! Import CarList: Import CarList from ./components/CarList at the top (can remove the CarCard import from App.jsx since CarList handles it now).
// =============================================================== //
// =============================================================== //
import CarCard from './CarCard'

// this component accepts a `cars` prop (the entire list).

function CarList({ cars }) { // todo: define it so that it receives the full array of cars.
    return (
        <div className="car-list"> {/* this renders the grid container */}
        {/* todo loop: inside this <div>, render CarCard for each car in the array. it is looping with .map()
        todo: Pass two props to each <CarCard/>:
    key={car.id} (React needs a unique key on every item created inside .map() so it doesn't throw a console warning).
    car={car} (passes the current car object into CarCard, just like car={cars[0]} did in Step 2).*/}
        </div>
    );
}

export default CarList; // todo update src/App.jsx! Import CarList: Import CarList from ./components/CarList at the top (can remove the CarCard import from App.jsx since CarList handles it now).
// =============================================================== //
// =============================================================== //
import CarCard from './CarCard'

// this component accepts a `cars` prop (the entire list).

function CarList({ cars }) { // todo: define it so that it receives the full array of cars.
    return (
        <div className="car-list"> {/* this renders the grid container */}
        {/* todo loop: inside this <div>, render CarCard for each car in the array. it is looping with .map()
        todo: Pass two props to each <CarCard/>:
    key={car.id} (React needs a unique key on every item created inside .map() so it doesn't throw a console warning).
    car={car} (passes the current car object into CarCard, just like car={cars[0]} did in Step 2).*/}
        </div>
    );
}

export default CarList; // todo update src/App.jsx! Import CarList: Import CarList from ./components/CarList at the top (can remove the CarCard import from App.jsx since CarList handles it now).
// =============================================================== //
// =============================================================== //
// Små hjælpefunktioner til at vise tal pænt på dansk.
// Dem må I gerne bruge uden at ændre i dem.

export function formatPrice(price) {
  return new Intl.NumberFormat('da-DK', {
    style: 'currency',
    currency: 'DKK',
    maximumFractionDigits: 0,
  }).format(price)
}

export function formatKm(km) {
  return new Intl.NumberFormat('da-DK').format(km) + ' km'
}

// Giver et lille ikon alt efter drivmiddel
export function fuelIcon(fuel) {
  switch (fuel) {
    case 'El':
      return '⚡️'
    case 'Hybrid':
      return '🔋'
    case 'Diesel':
      return '🛢'
    default:
      return '⛽️'
  }
}
// =============================================================== //
// =============================================================== //
import Header from './components/Header'
import CarCard from './components/CarCard'
import cars from './data/cars.js'

// Dette er jeres hovedkomponent. Alt det I ser i browseren starter herfra.
// Følg opgavebeskrivelsen i README.md – trin for trin.

function App() {
  return (
    <div className="app">
      <Header />
      <CarCard car={cars[0]}/>
    </div>
  )
}

export default App
// =============================================================== //
// =============================================================== //
import { formatPrice, formatKm, fuelIcon } from '../utils/format.js'

// todo this is a component which should accept a prop named `car`.
function CarCard({ car }) {
    return (
        <article className="car-card">
        <div className="car-image" style={{ background: car.color }}>
{fuelIcon(car.fuel)}
        </div>
            <div className="car-body">
                <h3>{car.brand} {car.model}
        </h3>
                <p className="car-meta">{car.year} · {formatKm(car.km)}
        </p>
                <span className="badge">{car.fuel}
        </span>
                <p className="car-price"> {formatPrice(car.price)}
                </p>
            </div>
        </article>
    );
};
export default CarCard;
// =============================================================== //
// =============================================================== //
/*
note: In JSX, `class` is written as `className`.
*/

// component that renders the header of the application
function Header() {
    return (
    <header className="header">
       
        <div>
            <h1>🚗Garagen</h1>
            <p className="tagline">Brugte biler til fair priser</p>
        </div>
    </header>
    );
};

export default Header;
// =============================================================== //
// =============================================================== //
import Header from './components/Header'
// Dette er jeres hovedkomponent. Alt det I ser i browseren starter herfra.
// Følg opgavebeskrivelsen i README.md – trin for trin.

function App() {
  return (
    <div className="app">
      <Header />
    </div>
  )
}

export default App
// =============================================================== //
// =============================================================== //
// Små hjælpefunktioner til at vise tal pænt på dansk.
// Dem må I gerne bruge uden at ændre i dem.

export function formatPrice(price) {
  return new Intl.NumberFormat('da-DK', {
    style: 'currency',
    currency: 'DKK',
    maximumFractionDigits: 0,
  }).format(price)
}

export function formatKm(km) {
  return new Intl.NumberFormat('da-DK').format(km) + ' km'
}

// Giver et lille ikon alt efter drivmiddel
export function fuelIcon(fuel) {
  switch (fuel) {
    case 'El':
      return '⚡️'
    case 'Hybrid':
      return '🔋'
    case 'Diesel':
      return '🛢'
    default:
      return '⛽️'
  }
}
// =============================================================== //
// =============================================================== //
/*
note: In JSX, `class` is written as `className`.
*/

// component that renders the header of the application
function Header() {
    return (
    <header>
        <className="header">
        <div>
            <h1>
                🚗 Garagen
                <p className="tagline">
                    Used cars at fair prices!
                </p>
            </h1>
        </div>
    </header>

    );
};

export default Header;
// =============================================================== //
// =============================================================== //
const Header = () => {
  return (
    <header className="header">
      <div>
        <h1>🚗 Garagen</h1>
        <p className="tagline">Used cars at fair prices</p>
      </div>
    </header>
  );
};

export default Header;
// =============================================================== //
// =============================================================== //
<div>
        for each item in array:
            return a Component(key = item.id, item = item)

</div>

function CarList({ cars }) {
  return (
    <div className="car-list">
      {cars.map((car) => (
        <CarItem key={car.id} car={car} />
      ))}
    </div>
  );
}

function CarList({ cars }) {
  return (
    <div className="car-list">
      {cars.map(function (car) {
        return <CarItem key={car.id} car={car} />;
      })}
    </div>
  );
}

  // removes the ID if it is already in the list, or adds it if it is not.
  function toggleFavorite(id) {
  if (selectedItems.includes(id)) {
	  const updatedItems = selectedItems.filter(function (currentID) {
		  return currentID ! == targetId;
  });
  setSelectedItems(updatedItems);
  } else {
	  const updatedItems = [selectedItems, targedId];
	  setSelectedItems(updatedItems);
  }
 }

function funcName(id)
// =============================================================== //
// =============================================================== //
setFavorite(banana => {
  return banana.filter(fav => fav !== id)
})
// =============================================================== //
// =============================================================== //
